import logging
from datetime import datetime

logger = logging.getLogger("capplanner.audit")


async def log_audit_event(
    action: str,
    user_email: str,
    resource_type: str,
    resource_id: str | None = None,
    details: dict | None = None,
    ip_address: str | None = None,
):
    """Log an audit event for security-sensitive actions.

    Audit events include: login/logout, user management, settings changes,
    API key operations, role changes, and AI prompt modifications.
    """
    event = {
        "timestamp": datetime.utcnow().isoformat(),
        "action": action,
        "user": user_email,
        "resource_type": resource_type,
        "resource_id": resource_id,
        "details": details,
        "ip_address": ip_address,
    }
    logger.info("AUDIT: %s", event)
    # TODO: Persist to database audit_log table
