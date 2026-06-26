from fastapi import FastAPI, Depends, HTTPException, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database import engine, get_db
from app.models import Base, CRMEvent, Rule, AuditLog
from app.schemas import CRMEventIn, RuleCreate
from app.rules_engine import rule_matches
from app.actions import perform_action

app = FastAPI(title="Orbit Rules Worker")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.post("/rules")
async def create_rule(rule_in: RuleCreate, db: AsyncSession = Depends(get_db)):
    rule = Rule(**rule_in.model_dump())
    db.add(rule)
    await db.commit()
    await db.refresh(rule)
    return {"message": "Rule created", "rule_id": rule.id}


@app.post("/events")
async def consume_event(
    event_in: CRMEventIn,
    x_tenant_id: str = Header(...),
    db: AsyncSession = Depends(get_db)
):
    if x_tenant_id != event_in.tenant_id:
        raise HTTPException(status_code=403, detail="tenant_id mismatch")

    event = CRMEvent(**event_in.model_dump())
    db.add(event)

    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        return {"status": "duplicate", "message": "Event already processed"}

    query = select(Rule).where(
        Rule.tenant_id == event_in.tenant_id,
        Rule.event_type == event_in.event_type,
        Rule.is_active == True
    )

    result = await db.execute(query)
    rules = result.scalars().all()

    matched_rules = []

    for rule in rules:
        if rule_matches(rule, event_in.payload):
            action_result = await perform_action(
                rule.action_type,
                rule.action_payload
            )

            audit = AuditLog(
                tenant_id=event_in.tenant_id,
                event_type=event_in.event_type,
                rule_name=rule.name,
                action_type=rule.action_type,
                status="success",
                message=action_result
            )

            db.add(audit)
            matched_rules.append(rule.name)

    if not matched_rules:
        audit = AuditLog(
            tenant_id=event_in.tenant_id,
            event_type=event_in.event_type,
            status="no_rule_matched",
            message="No deterministic rule matched"
        )
        db.add(audit)

    await db.commit()

    return {
        "status": "processed",
        "matched_rules": matched_rules
    }


@app.get("/audit/{tenant_id}")
async def get_audit_logs(
    tenant_id: str,
    x_tenant_id: str = Header(...),
    db: AsyncSession = Depends(get_db)
):
    if tenant_id != x_tenant_id:
        raise HTTPException(status_code=403, detail="Access denied")

    result = await db.execute(
        select(AuditLog).where(AuditLog.tenant_id == tenant_id)
    )

    logs = result.scalars().all()
    return logs