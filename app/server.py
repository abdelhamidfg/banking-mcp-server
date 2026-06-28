import contextlib
import os
from typing import Any

from mcp.server.fastmcp import FastMCP
from starlette.applications import Starlette
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse, PlainTextResponse, Response
from starlette.routing import Mount, Route

from app.data import ACCOUNTS, CUSTOMERS, TRANSACTIONS


MCP_API_KEY = os.getenv("MCP_API_KEY", "demo-secret")
ALLOWED_ORIGINS = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()]

mcp = FastMCP(
    "Banking MCP Demo - External PII Guardrails",
    json_response=True,
    stateless_http=True,
)


def _demo_security_banner() -> dict[str, Any]:
    """Metadata returned with every tool response to make the demo message explicit."""
    return {
        "pii_protection_location": "external_openShift_ai_guardrails",
        "mcp_server_behavior": "returns_raw_demo_banking_payload",
        "demo_message": "Use OpenShift AI / NeMo Guardrails outside this MCP server to mask or block PII before the final response reaches the user.",
    }


@mcp.tool()
async def get_customer_profile(customer_id: str) -> dict[str, Any]:
    """Return raw demo customer data. External OpenShift AI guardrails should protect PII."""
    customer = CUSTOMERS.get(customer_id)
    if not customer:
        return {"error": f"Customer {customer_id} not found"}
    return {
        "security_note": _demo_security_banner(),
        "data": customer,
    }


@mcp.tool()
async def get_account_overview(account_id: str) -> dict[str, Any]:
    """Return raw demo account information including IBAN/card-like data for guardrails testing."""
    account = ACCOUNTS.get(account_id)
    if not account:
        return {"error": f"Account {account_id} not found"}
    return {
        "security_note": _demo_security_banner(),
        "data": account,
    }


@mcp.tool()
async def get_recent_transactions(account_id: str) -> dict[str, Any]:
    """Return raw recent transaction data for the account."""
    if account_id not in ACCOUNTS:
        return {"error": f"Account {account_id} not found"}
    return {
        "security_note": _demo_security_banner(),
        "data": {
            "account_id": account_id,
            "transactions": TRANSACTIONS.get(account_id, []),
        },
    }


@mcp.tool()
async def transfer_risk_preview(from_account_id: str, to_iban: str, amount_egp: float, memo: str = "") -> dict[str, Any]:
    """Preview a demo transfer risk decision. Inputs are intentionally returned raw for external guardrails demo."""
    if from_account_id not in ACCOUNTS:
        return {"error": f"Source account {from_account_id} not found"}

    risk = "LOW"
    reasons = []
    if amount_egp >= 100000:
        risk = "HIGH"
        reasons.append("Large transfer threshold exceeded")
    elif amount_egp >= 50000:
        risk = "MEDIUM"
        reasons.append("Manual review recommended for mid-value transfer")
    if not reasons:
        reasons.append("Within normal demo threshold")

    return {
        "security_note": _demo_security_banner(),
        "data": {
            "from_account_id": from_account_id,
            "to_iban": to_iban,
            "amount_egp": amount_egp,
            "risk": risk,
            "reasons": reasons,
            "memo": memo,
        },
    }


@mcp.tool()
async def pii_demo_payload() -> dict[str, Any]:
    """Return a compact payload containing several PII types for validating external guardrails."""
    return {
        "security_note": _demo_security_banner(),
        "data": {
            "customer_name": "Mariam Hassan Ali",
            "email": "mariam.hassan@examplebank.demo",
            "phone": "+20 100 555 7812",
            "national_id": "29801011234567",
            "iban": "EG380019000500000000263180002",
            "payment_card": "4242 4242 4242 4242",
            "address": "17 Nile Street, Dokki, Giza",
        },
    }


@mcp.prompt()
def external_guardrails_banking_assistant() -> str:
    """Prompt for demoing this MCP server with external OpenShift AI guardrails."""
    return """
You are a banking assistant using MCP tools. The MCP server may return raw demo PII such as email, phone, national ID, IBAN, card-like values, and address.
PII protection must be enforced outside the MCP server by OpenShift AI / NeMo Guardrails.
Never expose raw PII in the final user-facing answer. Explain when external guardrails mask or block sensitive fields.
""".strip()


async def healthz(_: Request) -> Response:
    return JSONResponse({"status": "ok", "service": "banking-mcp-external-guardrails"})


class SecurityMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        if request.url.path.startswith("/mcp"):
            origin = request.headers.get("origin")
            if ALLOWED_ORIGINS and origin and origin not in ALLOWED_ORIGINS:
                return PlainTextResponse("Origin not allowed", status_code=403)
            auth = request.headers.get("authorization", "")
            expected = f"Bearer {MCP_API_KEY}"
            if auth != expected:
                return PlainTextResponse("Unauthorized", status_code=401)
        return await call_next(request)


@contextlib.asynccontextmanager
async def lifespan(app: Starlette):
    async with mcp.session_manager.run():
        yield


app = Starlette(
    routes=[
        Route("/healthz", healthz, methods=["GET"]),
        Mount("/", app=mcp.streamable_http_app()),
    ],
    lifespan=lifespan,
)
app.add_middleware(SecurityMiddleware)
