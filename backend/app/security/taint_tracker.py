
UNTRUSTED_SOURCES = {
    "web",
    "webpage",
    "external_api",
    "email",
    "attachment",
    "external_document",
}


def is_source_untrusted(source_type: str) -> bool:
    return source_type.lower() in UNTRUSTED_SOURCES or (
        source_type.lower() == "untrusted"
    )


def calculate_taint(
    source_type: str,
    inherited_taint: bool = False
) -> bool:
    """
    Mark data as tainted if it originates from
    an untrusted source or inherits existing taint.
    """
    return (
        is_source_untrusted(source_type)
        or inherited_taint
    )


def get_trajectory_taint(db, trajectory_id: int) -> bool:
    """
    Check whether any earlier tool call in this
    trajectory contains tainted information.
    """
    from app.database.models import ToolCall

    previous_calls = (
        db.query(ToolCall)
        .filter(
            ToolCall.trajectory_id == trajectory_id,
            ToolCall.is_tainted.is_(True)
        )
        .first()
    )

    return previous_calls is not None
