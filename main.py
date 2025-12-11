"""Run entrypoint for the MCP example.

This tries to use `fastmcp` if it's installed. If not available (or
if the package doesn't expose a runnable app), it falls back to a
small FastAPI app so you can run and test the service inside Codespaces.
"""
from typing import Optional

def make_fastapi_app():
    from fastapi import FastAPI
    from pydantic import BaseModel

    app = FastAPI(title="MCP Fallback API")

    class AddRequest(BaseModel):
        a: int
        b: int

    @app.get("/")
    def read_root():
        return {"status": "ok", "service": "fallback-fastapi"}

    @app.post("/add")
    def add(req: AddRequest):
        return {"result": req.a + req.b}

    return app


def run():
    # Prefer fastmcp if available
    try:
        import fastmcp

        # Try to use a common pattern: the package may expose FastMCP
        FastMCP = getattr(fastmcp, "FastMCP", None)
        if FastMCP is None:
            raise ImportError("fastmcp.FastMCP not found")

        mcp = FastMCP("Demo 🚀")

        @mcp.tool
        def add(a: int, b: int) -> int:
            return a + b

        # If the package exposes an ASGI app attribute, run it; otherwise
        # call mcp.run() which may start its own server or REPL.
        app = getattr(mcp, "app", None)
        if app is not None:
            import uvicorn

            uvicorn.run(app, host="0.0.0.0", port=8000)
        else:
            # best-effort: try to pass host/port if supported
            try:
                mcp.run(host="0.0.0.0", port=8000)
            except TypeError:
                mcp.run()

    except Exception:
        # Fallback to FastAPI so the Codespace can run the service
        app = make_fastapi_app()
        import uvicorn

        uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    run()
