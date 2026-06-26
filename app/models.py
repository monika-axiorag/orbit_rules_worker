from sqlalchemy import Column, Integer, String, Boolean, JSON, DateTime, UniqueConstraint
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class CRMEvent(Base):
    __tablename__ = "crm_events"

    id = Column(Integer, primary_key=True)
    tenant_id = Column(String, nullable=False)
    event_type = Column(String, nullable=False)
    payload = Column(JSON, nullable=False)
    idempotency_key = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("tenant_id", "idempotency_key", name="uq_tenant_idempotency"),
    )


class Rule(Base):
    __tablename__ = "rules"

    id = Column(Integer, primary_key=True)
    tenant_id = Column(String, nullable=False)
    name = Column(String, nullable=False)
    event_type = Column(String, nullable=False)
    field = Column(String, nullable=False)
    operator = Column(String, nullable=False)
    value = Column(String, nullable=False)
    action_type = Column(String, nullable=False)
    action_payload = Column(JSON, nullable=False)
    is_active = Column(Boolean, default=True)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)
    tenant_id = Column(String, nullable=False)
    event_type = Column(String, nullable=False)
    rule_name = Column(String, nullable=True)
    action_type = Column(String, nullable=True)
    status = Column(String, nullable=False)
    message = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)