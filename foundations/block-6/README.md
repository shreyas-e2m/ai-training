# Block 6 — Postman Collection & Minimal MCP Server

This folder contains two deliverables for Block 6:

1. **Postman Collection** (`jsonplaceholder.postman_collection.json`) — one request for each HTTP method (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) against [JSONPlaceholder](https://jsonplaceholder.typicode.com).
2. **Minimal Python MCP Server** (`mcp-server/server.py`) — a tiny Model Context Protocol server using the official `mcp` Python SDK (`v2`, `MCPServer`) over `stdio`.

## Folder Structure

```text
foundations/block-6/
├── jsonplaceholder.postman_collection.json
├── README.md
└── mcp-server/
    ├── requirements.txt
    └── server.py
```

---

## 1. Postman Collection

Included requests (using collection variable `baseUrl = https://jsonplaceholder.typicode.com`):

| Method | Name | Endpoint | Expected Status |
| --- | --- | --- | --- |
| `GET` | GET Post | `{{baseUrl}}/posts/1` | `200 OK` |
| `POST` | POST Create Post | `{{baseUrl}}/posts` | `201 Created` |
| `PUT` | PUT Replace Post | `{{baseUrl}}/posts/1` | `200 OK` |
| `PATCH` | PATCH Update Post | `{{baseUrl}}/posts/1` | `200 OK` |
| `DELETE` | DELETE Post | `{{baseUrl}}/posts/1` | `200 OK` |

### Import & Run in Postman

1. Open Postman.
2. Click **Import** (top left of the workspace).
3. Drag and drop `foundations/block-6/jsonplaceholder.postman_collection.json` (or click **files** to browse for it).
4. Open **JSONPlaceholder CRUD (Block 6)** in the sidebar.
5. Select any request and click **Send** — or click the collection's `...` menu → **Run collection** to run all 5 requests and verify the test assertions.

---

## 2. Minimal MCP Server (Python)

Exposes two tools over `stdio` transport:

- `greet(name: str) -> str` — returns a greeting message.
- `add(a: int, b: int) -> int` — adds two integers.

### Prerequisites

- Python **3.11+** (tested with `python --version`)
- Node.js / `npx` (optional, only needed for the interactive MCP Inspector)

### Exact Setup & Run Commands

1. Navigate to the MCP server folder:

   ```powershell
   cd foundations/block-6/mcp-server
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell):**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependency:

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the server (exact command, `stdio` transport):**

   ```bash
   python server.py
   ```

   > Because MCP uses `stdio` by default, `python server.py` waits silently for JSON-RPC messages on standard input instead of printing a banner or opening a port. Press `Ctrl+C` to stop it.

### Interactive Testing with MCP Inspector (Optional)

With the virtual environment activated:

```bash
mcp dev server.py
```

This launches the MCP Inspector in your browser where you can list and invoke `greet` and `add`.

> **Windows note:** If PowerShell blocks `Activate.ps1` or `npx`/`npm` with a script execution policy error, run the commands in **Command Prompt (`cmd`)** using `.venv\Scripts\activate.bat`, or allow local scripts for your user once with `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
