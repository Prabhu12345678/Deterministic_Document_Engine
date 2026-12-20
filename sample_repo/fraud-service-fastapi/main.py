"""Fraud Detection FastAPI Service with SQLAlchemy and Celery."""

from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from celery import shared_task

app = FastAPI(title="Fraud Detection Service")


class FraudCheckRequest(BaseModel):
    order_id: str = Field(..., min_length=4)
    amount: float = Field(..., gt=0)
    country_code: str = Field(..., min_length=2, max_length=2)


class FraudAssessment:
    __tablename__ = "fraud_assessments"
    id: int
    order_id: str
    risk_score: float


def get_current_user():
    return {"role": "RISK_ANALYST"}


@app.post("/v1/fraud/evaluate")
def evaluate_transaction(payload: FraudCheckRequest, user=Depends(get_current_user)):
    """Evaluate incoming transaction for fraud risk and persist assessment."""
    if payload.amount > 100000:
        raise HTTPException(status_code=400, detail="Exceeds single-transaction threshold")
    score = compute_risk_score(payload.amount, payload.country_code)
    db_session.save(score)
    publish_verdict_task.delay(payload.order_id, score)
    return {"order_id": payload.order_id, "risk_score": score}


def compute_risk_score(amount: float, country_code: str) -> float:
    """Compute deterministic heuristic risk score."""
    if country_code in ("XX", "YY"):
        return 0.95
    return 0.15 if amount < 5000 else 0.55


@shared_task
def publish_verdict_task(order_id: str, risk_score: float):
    """Async Celery worker publishing fraud verdict to Kafka."""
    kafka_producer.publish("fraud.verdicts", {"order_id": order_id, "risk_score": risk_score})
    return True
