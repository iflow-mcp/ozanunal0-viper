import asyncio
import sys

def main():
    """Entry point for the Viper MCP server."""
    try:
        # Import the main function from src.mcp_server
        from src.mcp_server import main as mcp_main
        asyncio.run(mcp_main())
    except KeyboardInterrupt:
        print("MCP server stopped by user", file=sys.stderr)
        sys.exit(0)
    except Exception as e:
        print(f"Critical error in entry point: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        sys.exit(1)