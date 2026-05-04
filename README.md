# MCP Server Deployment

A Model Context Protocol (MCP) server implementation for deployment management.

## Features

- MCP server for handling deployment operations
- Built with Python 3.13+
- Uses `mcp` library for protocol implementation

## Installation

### Using uv (recommended)

```bash
# Install dependencies
uv sync

# Run the server
uv run mcpserver
```

### Using pip

```bash
pip install -e .
```

## Usage

Run the MCP server:

```bash
python -m mcpserver
```

Or use the convenience script:

```bash
python main.py
```

## Project Structure

```
mcp_server_deployment/
├── src/
│   └── mcpserver/
│       ├── __init__.py
│       ├── __main__.py
│       └── deployment.py
├── main.py
├── pyproject.toml
└── README.md
```

## Development

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
# Install in development mode
uv sync

# Run the server
uv run mcpserver
```

## License

MIT License
