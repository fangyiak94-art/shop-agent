"""Support agent for an online shop. Run it with `adk web` from the repo root."""
import os

from google.adk.agents import Agent

from .db import build_database
from .model import build_model
from .tools import TOOLS

INSTRUCTION = """You are the support assistant for an online shop.
The signed-in customer is {customer_email?}.
Use the tools to answer questions about orders and refunds. Be brief and friendly."""

build_database()

# Sign a customer into each session so `adk web` behaves like the notebook, which signs in
# Alice by default. adk-web sessions start with empty state, so without this the tools see
# customer_email=None and every lookup returns "not found". Override with SHOP_CUSTOMER.
# Sessions that already carry a customer_email (e.g. seeded via the API) are left untouched.
DEFAULT_CUSTOMER = os.environ.get("SHOP_CUSTOMER", "alice@example.com")


def _sign_in_default_customer(callback_context):
  if not callback_context.state.get("customer_email"):
    callback_context.state["customer_email"] = DEFAULT_CUSTOMER
  return None


root_agent = Agent(name="support_agent", model=build_model(), instruction=INSTRUCTION,
                   tools=TOOLS, before_agent_callback=_sign_in_default_customer)
