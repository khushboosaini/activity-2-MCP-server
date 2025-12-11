"""Simple MCP server example using the FastMCP library.

This example will try to import `fastmcp` and use it if available.
If `fastmcp` is not installed, it falls back to a minimal FastAPI server
so you can still run and test locally with `uvicorn`.

Run (PowerShell):
    python -m pip install -r requirements.txt
    uvicorn server:app --reload --port 8000

Endpoints provided:
- GET  /           -> basic hello
- GET  /health     -> health check
- POST /mcp/respond -> example MCP-style request handler (JSON)
"""
import json
import logging
from typing import Any, Dict

log = logging.getLogger("fastmcp_example")
logging.basicConfig(level=logging.INFO)


def make_app():
    try:
        import fastmcp

        log.info("fastmcp detected; creating MCP app")

        # The real FastMCP API may differ; this tries to use common patterns.
        # If the installed package exposes a create_app or MCP class, adapt here.
        if hasattr(fastmcp, "create_app"):
            app = fastmcp.create_app()
        elif hasattr(fastmcp, "MCP"):
            app = fastmcp.MCP()
        else:
            # fallback: some fastmcp versions may just expose an ASGI app
            app = getattr(fastmcp, "app", None)
            if app is None:
                raise RuntimeError("fastmcp package found but no known entry points")

        # Add a minimal handler if the API supports decorator-style routes
        try:
            @app.post("/mcp/respond")
            async def respond(payload: Dict[str, Any]):
                # Example: expect {"input": "..."}
                user_input = payload.get("input") if isinstance(payload, dict) else None
                return {"reply": f"Echo from FastMCP server: {user_input}"}
        except Exception:
            # If decorator-style not available, just log that the app exists.
            log.info("fastmcp app created but couldn't register example route; inspect fastmcp API")

        return app

    except Exception:
        # Fallback to FastAPI so the example is runnable without fastmcp installed.
        from fastapi import FastAPI
        from pydantic import BaseModel

        log.info("fastmcp not available; using FastAPI fallback for testing")

        app = FastAPI()

        class MCPRequest(BaseModel):
            input: Any = None

        @app.get("/")
        async def root():
            return {"message": "Simple MCP-like server (FastAPI fallback)"}

        @app.get("/health")
        async def health():
            return {"status": "ok"}

        @app.post("/mcp/respond")
        async def respond(req: MCPRequest):
            user_input = req.input
            # Minimal example logic: echo with simple transformation
            reply = {
                "reply": f"Echo from MCP fallback: {user_input}",
                "metadata": {"length": len(str(user_input))}
            }
            return reply

        return app


app = make_app()


if __name__ == "__main__":
    # When run directly, start uvicorn
    import uvicorn

    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
