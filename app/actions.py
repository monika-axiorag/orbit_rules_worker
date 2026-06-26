async def perform_action(action_type: str, action_payload: dict):
    if action_type == "assign_owner":
        return f"Assigned owner {action_payload.get('owner_id')}"

    if action_type == "send_email":
        return f"Email sent using template {action_payload.get('template_id')}"

    if action_type == "create_task":
        return f"Task created: {action_payload.get('title')}"

    if action_type == "update_stage":
        return f"Stage updated to {action_payload.get('stage')}"

    return "Unknown action"