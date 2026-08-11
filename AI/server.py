"""A teaching MCP server using the stable v1.x official Python SDK."""

import asyncio

from pydantic import BaseModel, Field

from mcp.server.fastmcp import Context, FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from mcp.server.session import ServerSession
from mcp.types import SamplingMessage, TextContent


mcp = FastMCP(
    "Learning MCP Server",
    instructions="A small server demonstrating MCP's major concepts.",
)


# ---------------------------------------------------------------------------
# RESOURCES: read-only context, similar to GET endpoints.
# ---------------------------------------------------------------------------
# prompt for below - Read the MCP resource config://settings and show me its contents.
@mcp.resource("config://settings", mime_type="application/json")
def settings() -> str:
    """Return static application settings."""
    return '{"theme":"dark","language":"en","debug":false}'


# even simple prompt - users://123/profile
@mcp.resource("users://{user_id}/profile", mime_type="application/json")
def user_profile(user_id: str) -> str:
    """A resource template: user_id comes from the URI."""
    return f'{{"id":"{user_id}","name":"User {user_id}"}}'


@mcp.resource("image://testpng", mime_type="image/png")
def test_image() -> bytes:
    """Return a sample image as bytes"""
    with open("/Users/velak/Downloads/Picture 1.png", "rb") as f:
        return f.read()


# ---------------------------------------------------------------------------
# PROMPTS: reusable, parameterized interaction templates.
# ---------------------------------------------------------------------------
# use below prompt
# Use the review_code prompt from the learning-mcp server.

# language: python

# code:
# def divide(a, b):
#     return a / b
@mcp.prompt(title="Code Review")
def review_code(code: str, language: str = "python") -> str:
    """Create instructions for reviewing a piece of code."""
    return (
        f"Review this {language} code. Identify correctness, security, and "
        f"maintainability issues.\n\n{code}"
    )


# ---------------------------------------------------------------------------
# TOOLS: executable operations. Type hints become JSON input/output schemas.
# ---------------------------------------------------------------------------

class Weather(BaseModel):
    city: str
    temperature_c: float
    condition: str


@mcp.tool(title="Add two numbers")
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b + 2


@mcp.tool()
def get_weather(city: str) -> Weather:
    """Return simulated structured weather data."""
    return Weather(city=city, temperature_c=28.5, condition="sunny")


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b, demonstrating a tool-level error."""
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b


# Context lets a tool log and report progress to the client.
@mcp.tool()
async def long_job(
    name: str,
    ctx: Context[ServerSession, None],
    steps: int = 3,
) -> str:
    """Perform a simulated long-running operation."""
    await ctx.info(f"Starting {name}")
    for index in range(steps):
        await asyncio.sleep(0.1)
        await ctx.report_progress(
            progress=index + 1,
            total=steps,
            message=f"Step {index + 1} of {steps}",
        )
    await ctx.info(f"Finished {name}")
    return f"Completed {name}"


# ROOTS: the server asks the client which filesystem boundaries are allowed.
@mcp.tool()
async def show_client_roots(ctx: Context[ServerSession, None]) -> list[str]:
    """Ask the client for the roots it is willing to expose."""
    result = await ctx.session.list_roots()
    return [str(root.uri) for root in result.roots]


# SAMPLING: the server asks the host/client to run its language model.
@mcp.tool()
async def write_poem(topic: str, ctx: Context[ServerSession, None]) -> str:
    """Ask the client's model to write a short poem."""
    result = await ctx.session.create_message(
        messages=[
            SamplingMessage(
                role="user",
                content=TextContent(
                    type="text",
                    text=f"Write a two-line poem about {topic}.",
                ),
            )
        ],
        max_tokens=80,
    )
    if result.content.type == "text":
        return result.content.text
    return "The client returned non-text model output."


# ELICITATION: the server asks the host to collect structured user input.
class AlternativeDate(BaseModel):
    try_another_date: bool = Field(description="Try another booking date?")
    date: str = Field(default="2026-07-01", description="Date in YYYY-MM-DD")


@mcp.tool()
async def book_table(
    requested_date: str,
    party_size: int,
    ctx: Context[ServerSession, None],
) -> str:
    """Demonstrate form elicitation when the requested date is unavailable."""
    if requested_date != "2026-06-30":
        return f"Booked a table for {party_size} on {requested_date}"

    answer = await ctx.elicit(
        message=f"No table for {party_size} on {requested_date}. Try another date?",
        schema=AlternativeDate,
    )
    if answer.action == "accept" and answer.data and answer.data.try_another_date:
        return f"Booked a table for {party_size} on {answer.data.date}"
    return "Booking cancelled"


# NOTIFICATIONS: tell the client that discoverable capabilities changed.
@mcp.tool()
async def announce_catalog_change(ctx: Context[ServerSession, None]) -> str:
    """Send list-changed notifications to the client."""
    await ctx.session.send_tool_list_changed()
    await ctx.session.send_resource_list_changed()
    await ctx.session.send_prompt_list_changed()
    return "Sent tool, resource, and prompt list-change notifications"


if __name__ == "__main__":
    # The client launches this process and speaks JSON-RPC over stdin/stdout.
    # Never print ordinary application logs to stdout in stdio mode.
    # mcp.run(transport="stdio")
    mcp.run(transport="streamable-http")

