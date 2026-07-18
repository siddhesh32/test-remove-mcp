from fastmcp import FastMCP
import random
import json


mcp = FastMCP()

@mcp.resource("info://server")
def server_info():
    """Return server information."""
    return {
        "name": "My FastMCP Server",
        "version": "1.0.0",
        "description": "A simple FastMCP server example."
    }

@mcp.tool
def random_number():
    """Generate a random number between 1 and 100."""
    return random.randint(1, 100)

@mcp.tool
def save_to_json(data, filename):
    """Save data to a JSON file."""
    with open(filename, 'w') as f:
        json.dump(data, f)

@mcp.tool
def load_from_json(filename):
    """Load data from a JSON file."""
    with open(filename, 'r') as f:
        return json.load(f)
    
@mcp.tool
def greet(name):
    """Greet a user by name."""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)