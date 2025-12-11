# Simple FastMCP Server Example

This small example shows a minimal MCP server using the `fastmcp` library. If
`fastmcp` isn't installed, the example falls back to a `FastAPI` app so you can
run and experiment locally.

Files:
- `server.py`: example server (tries `fastmcp`, falls back to `FastAPI`).
- `requirements.txt`: dependencies to install.

Quick start (PowerShell):

```powershell
python -m pip install -r "c:/work/BSI - AI/AI activities/activity_2/requirements.txt"
cd "c:/work/BSI - AI/AI activities/activity_2"
uvicorn server:app --reload --port 8000
```

Try the endpoints:
- `GET http://127.0.0.1:8000/` -> hello
- `GET http://127.0.0.1:8000/health` -> health check (FastAPI fallback)
- `POST http://127.0.0.1:8000/mcp/respond` with JSON `{ "input": "hello" }` -> example reply

Notes:
- If you have `fastmcp` installed, adapt `server.py` to match the real library API.
- The fallback is intended for local testing and demonstration.
