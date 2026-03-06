"""Run the Proxell MCP server with Streamable HTTP transport."""

from proxell_mcp.server import mcp
from proxell_mcp.config import settings


def main():
    mcp.run(
        transport="streamable-http",
        host=settings.mcp_host,
        port=settings.mcp_port,
        stateless_http=True,
        json_response=True,
    )


if __name__ == "__main__":
    main()
