# MCP Python tutorial

This project demonstrates the current stable v1.x API of the official MCP
Python SDK. The version is intentionally capped below v2 because v2 is still a
prerelease as of 2026-06-30.

## Run it

With `uv`:

```bash
cd /path/to/mcp_python_tutorial
uv sync
uv run python client.py
```

Or with a virtual environment and pip:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install "mcp[cli]>=1.28,<2"
python client.py
```

`client.py` launches `server.py` as a child process. Their JSON-RPC messages
travel through stdin/stdout, so no port or API key is needed.

## Concept map

| Concept | Where to look |
|---|---|
| Host/client | `client.py` and its `ClientSession` |
| Server | `server.py` and `FastMCP` |
| Initialization/capabilities | `session.initialize()` |
| Discovery | `list_tools`, `list_resources`, `list_prompts` |
| Tools | `add`, `get_weather`, `divide` |
| Structured output | `Weather` return model |
| Resources | `settings`, `user_profile` |
| Resource templates | `users://{user_id}/profile` |
| Prompts | `review_code` |
| Logging/progress | `long_job` |
| Roots | `show_client_roots` and `list_allowed_roots` |
| Sampling | `write_poem` and `sample_model` |
| Elicitation | `book_table` and `ask_user` |
| Notifications | `announce_catalog_change` |
| stdio transport | `mcp.run(transport="stdio")` |
| Streamable HTTP | `http_client.py` |

## Try Streamable HTTP

Change the final line in `server.py` to:

```python
mcp.run(transport="streamable-http")
```

Run the server and client in separate terminals:

```bash
uv run python server.py
uv run python http_client.py
```

The HTTP example intentionally omits roots, sampling, and elicitation callbacks
to stay minimal. They can be passed to `ClientSession` exactly as in
`client.py`.

## Where the language model is

MCP itself does not provide a model. In this tutorial, `sample_model()` returns
a fixed response. A real host would implement that callback by calling its
chosen model provider and translating the result into `CreateMessageResult`.

## Production security checklist

- Treat MCP servers as executable software and install only trusted code.
- Grant the smallest filesystem roots and API scopes possible.
- Ask for confirmation before destructive or external side effects.
- Validate all tool inputs server-side.
- Keep secrets out of tool descriptions, logs, prompts, and resources.
- For remote servers, use HTTPS and the SDK's OAuth support with a real
  authorization server; do not invent a token format or hard-code bearer keys.
- When hosting locally over HTTP, bind to `127.0.0.1`, validate `Origin`, and
  authenticate clients.

