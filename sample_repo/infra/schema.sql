CREATE TABLE IF NOT EXISTS orders (
    order_id VARCHAR(64) PRIMARY KEY,
    merchant_id VARCHAR(64) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    status VARCHAR(32) NOT NULL
);

CREATE TABLE IF NOT EXISTS fraud_assessments (
    id SERIAL PRIMARY KEY,
    order_id VARCHAR(64) NOT NULL,
    risk_score NUMERIC(4, 2) NOT NULL
);

CREATE OR REPLACE FUNCTION archive_settled_orders() RETURNS VOID AS $$
BEGIN
    UPDATE orders SET status = 'ARCHIVED' WHERE status = 'SETTLED';
END;
$$ LANGUAGE plpgsql;
