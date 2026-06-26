from app.worker import celery_app

@celery_app.task
def run_scheduled_automation(tenant_id: str, automation_name: str):
    print(f"Running scheduled automation for tenant={tenant_id}, name={automation_name}")
    return {
        "tenant_id": tenant_id,
        "automation": automation_name,
        "status": "completed"
    }