"""Tests for deep statement-level call tracing, polyglot inheritance, config, and SQL lineage."""

from __future__ import annotations

from pathlib import Path

from doc_engine.cli import run_pipeline
from doc_engine.parser_engine import analyze_repository


def test_polyglot_inheritance_imports_sql_config_and_deep_call_trace(tmp_path: Path) -> None:
    repo = tmp_path / "polyglot_app"
    (repo / "api").mkdir(parents=True)
    (repo / "db").mkdir(parents=True)
    (repo / "config").mkdir(parents=True)

    # 1. Config files (JSON, TOML, ENV, INI/properties, XML) with secret values to verify redaction
    (repo / "config" / "appsettings.json").write_text(
        '{"Database": {"Host": "localhost", "Password": "super-secret-value"}, "Port": 8080}',
        encoding="utf-8",
    )
    (repo / "config" / "service.toml").write_text(
        '[service]\nname = "orders"\nmax_retries = 3\napi_key = "tok_live_12345"\n',
        encoding="utf-8",
    )
    (repo / "config" / "application.properties").write_text(
        "server.port=9090\ndb.secret=mysecret\n",
        encoding="utf-8",
    )
    (repo / "config" / ".env.example").write_text(
        "DATABASE_URL=postgres://localhost/app\nAUTH_TOKEN=replace_me\n",
        encoding="utf-8",
    )

    # 2. SQL schema with table + columns, view, index, trigger, procedure, DML
    (repo / "db" / "schema.sql").write_text(
        """
CREATE TABLE orders (
    id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    status VARCHAR(32) NOT NULL
);

CREATE VIEW active_orders AS SELECT id, status FROM orders WHERE status = 'ACTIVE';
CREATE INDEX idx_orders_customer ON orders (customer_id);
CREATE TRIGGER trg_orders_audit AFTER UPDATE ON orders BEGIN SELECT 1; END;
CREATE PROCEDURE archive_orders() BEGIN UPDATE orders SET status = 'ARCHIVED'; END;
""",
        encoding="utf-8",
    )

    # 3. Multi-hop Python backend (4+ levels deep: endpoint -> validate -> service -> repo -> leaf SQL/return)
    (repo / "api" / "base_repo.py").write_text(
        """
class BaseRepository:
    def persist_row(self, record):
        sql = "INSERT INTO orders (id, customer_id, status) VALUES (1, 2, 'NEW')"
        return sql
""",
        encoding="utf-8",
    )
    (repo / "api" / "order_repo.py").write_text(
        """
from api.base_repo import BaseRepository

class OrderRepository(BaseRepository):
    def save_order(self, order):
        return self.persist_row(order)
""",
        encoding="utf-8",
    )
    (repo / "api" / "order_service.py").write_text(
        """
from api.order_repo import OrderRepository

class OrderService:
    def validate_order(self, order):
        if order is None:
            raise ValueError("Order payload required")
        return True

    def finalize_order(self, order):
        repo = OrderRepository()
        return repo.save_order(order)

    def process_order(self, order):
        self.validate_order(order)
        return self.finalize_order(order)
""",
        encoding="utf-8",
    )
    (repo / "api" / "main.py").write_text(
        """
from fastapi import FastAPI
from api.order_service import OrderService

app = FastAPI()

@app.post("/orders")
def create_order(order):
    svc = OrderService()
    return svc.process_order(order)
""",
        encoding="utf-8",
    )

    # 4. Java class with extends & implements
    (repo / "api" / "PaymentService.java").write_text(
        """
public class PaymentService extends BaseService implements Payable, Auditable {
    public void charge(int amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException("Amount must be positive");
        }
        savePayment(amount);
    }
}
""",
        encoding="utf-8",
    )

    # 5. TypeScript class with extends & implements
    (repo / "api" / "CartController.ts").write_text(
        """
export class CartController extends BaseController implements ICartHandler {
    public checkout(cartId: string) {
        return fetch("/orders");
    }
}
""",
        encoding="utf-8",
    )

    out_dir = tmp_path / "docs_out"
    result = run_pipeline(repo, out_dir, force_full=True)
    analysis = result["analysis"]
    graph = result["graph"]
    use_cases = result["use_cases"]

    # Check config parsing & secret redaction
    app_cfg = next(f for f in analysis.files if f.relative_path == "config/appsettings.json")
    cfg_map = {e.key: e for e in app_cfg.config_entries}
    assert cfg_map["Database.Host"].value == "localhost"
    assert cfg_map["Database.Password"].value == "***REDACTED***"
    assert cfg_map["Database.Password"].is_redacted is True

    toml_cfg = next(f for f in analysis.files if f.relative_path == "config/service.toml")
    toml_map = {e.key: e for e in toml_cfg.config_entries}
    assert toml_map["service.api_key"].value == "***REDACTED***"

    # Check SQL DDL + columns + DML
    sql_file = next(f for f in analysis.files if f.relative_path == "db/schema.sql")
    entity_kinds = {e.kind for e in sql_file.database_entities}
    assert {"table", "view", "index", "trigger", "procedure"}.issubset(entity_kinds)
    orders_tbl = next(e for e in sql_file.database_entities if e.name == "orders")
    assert len(orders_tbl.columns) == 3

    # Check polyglot extends / implements extraction
    py_repo = next(f for f in analysis.files if f.relative_path == "api/order_repo.py")
    assert py_repo.classes[0].bases == ["BaseRepository"]

    java_file = next(f for f in analysis.files if f.relative_path == "api/PaymentService.java")
    assert set(["BaseService", "Payable", "Auditable"]).issubset(set(java_file.classes[0].bases))

    ts_file = next(f for f in analysis.files if f.relative_path == "api/CartController.ts")
    assert set(["BaseController", "ICartHandler"]).issubset(set(ts_file.classes[0].bases))

    # Check resolved Knowledge Graph edges: INHERITS_FROM, CALLS, IMPORTS, HAS_STATEMENT, NEXT_STATEMENT
    resolved_inherits = [
        (u, v) for u, v, d in graph.edges(data=True) if d.get("edge_type") == "INHERITS_FROM" and d.get("resolved")
    ]
    assert any("OrderRepository" in u and "BaseRepository" in v for u, v in resolved_inherits)

    stmt_nodes = [n for n, d in graph.nodes(data=True) if d.get("node_type") == "Statement"]
    assert len(stmt_nodes) > 0
    assert any(d.get("edge_type") == "HAS_STATEMENT" for _, _, d in graph.edges(data=True))
    assert any(d.get("edge_type") == "NEXT_STATEMENT" for _, _, d in graph.edges(data=True))

    # Check deep multi-hop call trace (depth >= 4: create_order -> process_order -> finalize_order -> save_order -> persist_row)
    create_uc = next(u for u in use_cases if u.entry_point == "create_order")
    trace_names = [s.function_name for s in create_uc.call_trace]
    assert "create_order" in trace_names
    assert "process_order" in trace_names
    assert "finalize_order" in trace_names
    assert "save_order" in trace_names
    assert "persist_row" in trace_names
    assert max(s.depth for s in create_uc.call_trace) >= 4
    assert any("persist_row" in ls for ls in create_uc.leaf_statements)

    # Check rendered LLD contains End-to-End Call Trace, Inheritance, SQL Lineage & Config Inventory
    lld_md = (out_dir / "LLD.md").read_text(encoding="utf-8")
    assert "End-to-End Call Trace" in lld_md
    assert "persist_row" in lld_md
    assert "Class Inheritance & Interface Implementation" in lld_md
    assert "SQL & Data Layer Table Lineage" in lld_md
    assert "Configuration Inventory (Secrets Redacted)" in lld_md
    assert "super-secret-value" not in lld_md
