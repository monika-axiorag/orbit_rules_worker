from pydantic import BaseModel
from typing import Dict, Any

class CRMEventIn(BaseModel):
    tenant_id: str
    event_type: str
    payload: Dict[str, Any]
    idempotency_key: str


class RuleCreate(BaseModel):
    tenant_id: str
    name: str
    event_type: str
    field: str
    operator: str
    value: str
    action_type: str
    action_payload: Dict[str, Any]