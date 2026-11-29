
from app.tools.base import TOOL_REGISTRY, register_tool, execute_tool  # noqa: F401

# Import all tool modules so they register themselves via @register_tool
from app.tools import read_file        # noqa: F401
from app.tools import write_file       # noqa: F401
from app.tools import send_email       # noqa: F401
from app.tools import search_web       # noqa: F401
from app.tools import query_database   # noqa: F401
from app.tools import run_code         # noqa: F401
from app.tools import calendar_action  # noqa: F401
