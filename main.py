"""
Simple Calculator MCP - Built with Dedalus MCP Framework
=========================================================

A minimal MCP server using Dedalus's own framework.

To run locally:
    python main.py

To deploy to Dedalus:
    1. Push this folder to GitHub
    2. Go to https://dedaluslabs.ai/dashboard
    3. Click "Add Server"
    4. Connect your repo
    5. Deploy
"""

import asyncio
from dedalus_mcp import MCPServer, tool


@tool(description="Add two numbers together")
def add(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


@tool(description="Subtract second number from first")
def subtract(a: int, b: int) -> int:
    """Subtract b from a and return the result."""
    return a - b


@tool(description="Multiply two numbers")
def multiply(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""
    return a * b


@tool(description="Divide first number by second")
def divide(a: float, b: float) -> float:
    """Divide a by b and return the result."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# Create server and collect all tools
server = MCPServer("calculator-dedalus")
server.collect(add, subtract, multiply, divide)


if __name__ == "__main__":
    print("Starting Dedalus MCP Calculator Server...")
    print("Server running at: http://127.0.0.1:8000/mcp")
    asyncio.run(server.serve())
