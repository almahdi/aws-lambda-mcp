"""
MCP Server Lambda Function
Copyright (c) 2025 Ali Almahdi - https://www.ali.ac
Licensed under the MIT License - see LICENSE file for details

AWS Lambda function implementing Model Context Protocol (MCP) server
with various tools for AI agent interaction.
"""

from aws_lambda_powertools.utilities.typing import LambdaContext
from awslabs.mcp_lambda_handler import MCPLambdaHandler

mcp = MCPLambdaHandler(name="ali-mcp-lambda-server", version="1.0.0")


@mcp.tool()
def hello_mcp(name: str) -> str:
    """Greet the user with their name."""
    return f"Hello, {name}! Welcome to your Alis MCP Lambda server."

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool()
def roll_dice() -> int:
    """Roll a dice."""
    import random
    return random.randint(1, 6)

@mcp.tool()
def echo_message(message: str) -> str:
    """Echo a message."""
    return message

def lambda_handler(event: dict, context: LambdaContext) -> dict:
    """AWS Lambda handler function."""
    return mcp.handle_request(event, context)