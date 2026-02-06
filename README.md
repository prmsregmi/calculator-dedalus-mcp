# Calculator MCP - Dedalus Framework

Built with Dedalus's own `dedalus-mcp` framework.

## Setup

```bash
pip install dedalus-mcp dedalus-labs
```

## Run Locally

```bash
python main.py
```

Server runs at: `http://127.0.0.1:8000/mcp`

## Deploy to Dedalus

1. Push this folder to GitHub repo
2. Go to https://dedaluslabs.ai/dashboard
3. Click "Add Server"
4. Connect your GitHub repo
5. Click "Deploy"

## Tools Provided

- `add(a, b)` - Add two numbers
- `subtract(a, b)` - Subtract b from a
- `multiply(a, b)` - Multiply two numbers
- `divide(a, b)` - Divide a by b

## Framework

This uses **Dedalus MCP** - Dedalus's lightweight (122 KB) MCP framework with:
- Decorator-based tool definition
- Portable, reusable tools
- Built-in DAuth support
