"""A tiny MCP host/client that exercises server.py."""

import asyncio
import sys
from pathlib import Path

from pydantic import AnyUrl

from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
from mcp.shared.context import RequestContext


HERE = Path(__file__).resolve().parent


# SAMPLING CALLBACK: a real host would call its configured LLM here. This
# deterministic implementation keeps the tutorial free of API keys.
async def sample_model(
    context: RequestContext[ClientSession, None],
    params: types.CreateMessageRequestParams,
) -> types.CreateMessageResult:
    print(f"[host] Server requested model sampling: {params.messages[0].content}")
    return types.CreateMessageResult(
        role="assistant",
        content=types.TextContent(
            type="text",
            text="Circuits dream beneath the moon,\nSilent prompts become a tune.",
        ),
        model="tutorial-fake-model",
        stopReason="endTurn",
    )


# ELICITATION CALLBACK: a GUI host would render requestedSchema as a form.
async def ask_user(
    context: RequestContext[ClientSession, None],
    params: types.ElicitRequestParams,
) -> types.ElicitResult:
    print(f"[host] Server asks the user: {params.message}")
    if params.mode == "url":
        print(f"[host] User should visit: {params.url}")
        return types.ElicitResult(action="accept")
    return types.ElicitResult(
        action="accept",
        content={"try_another_date": True, "date": "2026-07-01"},
    )


# ROOTS CALLBACK: these are the filesystem boundaries the host exposes.
async def list_allowed_roots(
    context: RequestContext[ClientSession, None],
) -> types.ListRootsResult:
    return types.ListRootsResult(
        roots=[types.Root(uri=HERE.as_uri(), name="Tutorial directory")]
    )


async def receive_log(params: types.LoggingMessageNotificationParams) -> None:
    print(f"[server log:{params.level}] {params.data}")


async def receive_message(message) -> None:
    """Observe server notifications such as tools/list_changed."""
    if isinstance(message, types.ServerNotification):
        print(f"[notification] {type(message.root).__name__}")


async def receive_progress(
    progress: float,
    total: float | None,
    message: str | None,
) -> None:
    print(f"[progress] {progress}/{total}: {message}")


def first_text(result: types.CallToolResult) -> str:
    for block in result.content:
        if isinstance(block, types.TextContent):
            return block.text
    return "<no text result>"


async def main() -> None:
    # STDIO TRANSPORT: the client launches one local server subprocess.
    server = StdioServerParameters(
        command=sys.executable,
        args=[str(HERE / "server.py")],
    )

    async with stdio_client(server) as (read_stream, write_stream):
        async with ClientSession(
            read_stream,
            write_stream,
            sampling_callback=sample_model,
            elicitation_callback=ask_user,
            list_roots_callback=list_allowed_roots,
            logging_callback=receive_log,
            message_handler=receive_message,
        ) as session:
            # LIFECYCLE + CAPABILITY NEGOTIATION
            initialized = await session.initialize()
            print("Protocol:", initialized.protocolVersion)
            print("Server:", initialized.serverInfo.name)

            # DISCOVERY
            tools = await session.list_tools()
            prompts = await session.list_prompts()
            resources = await session.list_resources()
            templates = await session.list_resource_templates()
            print("Tools:", [tool.name for tool in tools.tools])
            print("Prompts:", [prompt.name for prompt in prompts.prompts])
            print("Resources:", [str(item.uri) for item in resources.resources])
            print("Templates:", [item.uriTemplate for item in templates.resourceTemplates])

            # RESOURCE READS
            config = await session.read_resource(AnyUrl("config://settings"))
            profile = await session.read_resource(AnyUrl("users://alice/profile"))
            print("Config resource:", config.contents[0])
            print("Profile resource:", profile.contents[0])

            # PROMPT RETRIEVAL
            prompt = await session.get_prompt(
                "review_code",
                arguments={"code": "def add(a, b): return a + b", "language": "python"},
            )
            print("Prompt:", prompt.messages[0].content)

            # TOOL CALLS + STRUCTURED OUTPUT
            addition = await session.call_tool("add", {"a": 5, "b": 7})
            weather = await session.call_tool("get_weather", {"city": "Mumbai"})
            print("add:", addition.structuredContent)
            print("weather:", weather.structuredContent)

            # TOOL ERROR
            failed = await session.call_tool("divide", {"a": 10, "b": 0})
            print("divide error:", failed.isError, first_text(failed))

            # PROGRESS + LOGGING
            job = await session.call_tool(
                "long_job",
                {"name": "demo", "steps": 3},
                progress_callback=receive_progress,
            )
            print("long_job:", first_text(job))

            # ROOTS, SAMPLING, AND ELICITATION
            roots = await session.call_tool("show_client_roots", {})
            poem = await session.call_tool("write_poem", {"topic": "AI"})
            booking = await session.call_tool(
                "book_table",
                {"requested_date": "2026-06-30", "party_size": 2},
            )
            print("roots:", roots.structuredContent)
            print("poem:", first_text(poem))
            print("booking:", first_text(booking))

            # NOTIFICATIONS
            notice = await session.call_tool("announce_catalog_change", {})
            print("notifications:", first_text(notice))

            # UTILITY: verify that the connection is alive.
            await session.send_ping()
            print("Ping: OK")


if __name__ == "__main__":
    asyncio.run(main())

