"""Read-only employee lookup MCP server. Run with: python mcp_server.py"""
import os
import re

import psycopg
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()
mcp = FastMCP("hr-employee-readonly")
DATABASE_URL = os.getenv("DATABASE_URL", "")


@mcp.tool()
def get_leave_balance(employee_id: str) -> dict:
    """Return leave balance for one employee ID, for example E102."""
    if not re.fullmatch(r"E\d{3,8}", employee_id.upper()):
        return {"found": False}
    # The only SQL is fixed and parameterized. Connect with the read-only role.
    with psycopg.connect(DATABASE_URL, options="-c default_transaction_read_only=on") as conn:
        row = conn.execute(
            "SELECT employee_id, leave_days FROM employees WHERE employee_id = %s",
            (employee_id.upper(),),
        ).fetchone()
    return {"found": bool(row), "employee_id": row[0], "leave_days": row[1]} if row else {"found": False}


mcp.run()
