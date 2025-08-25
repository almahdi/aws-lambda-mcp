"""
MCP Client Lambda Function
Copyright (c) 2025 Ali Almahdi - https://www.ali.ac
Licensed under the MIT License - see LICENSE file for details

AWS Lambda function implementing MCP client with AI agent
for natural language processing and tool execution.
"""

import json
from strands import Agent
from mcp.client.streamable_http import streamablehttp_client
from strands.tools.mcp.mcp_client import MCPClient

# Global variables for reuse across Lambda invocations
streamable_http_mcp_client = None
agent = None

def initialize_agent():
    """Initialize the MCP client and agent if not already done."""
    global streamable_http_mcp_client, agent
    
    if agent is None:
        streamable_http_mcp_client = MCPClient(
            lambda: streamablehttp_client("https://g2644elsmoe55r7twzxpmjsj240kzdew.lambda-url.us-east-1.on.aws/")
        )
        
        # Initialize the agent with MCP tools
        streamable_http_mcp_client.__enter__()
        tools = streamable_http_mcp_client.list_tools_sync()
        agent = Agent(tools=tools)

def lambda_handler(event, context):
    """
    AWS Lambda handler function.
    
    Expected event format:
    {
        "message": "Your question or request for the agent"
    }
    
    Returns:
    {
        "statusCode": 200,
        "body": {
            "response": "Agent's response"
        }
    }
    """
    try:
        # Initialize agent if needed
        initialize_agent()
        
        # Extract message from event
        if isinstance(event, dict) and 'message' in event:
            message = event['message']
        elif isinstance(event, str):
            # Try to parse as JSON if it's a string
            try:
                parsed_event = json.loads(event)
                message = parsed_event.get('message', event)
            except json.JSONDecodeError:
                # If not JSON, treat the entire string as the message
                message = event
        else:
            return {
                'statusCode': 400,
                'body': json.dumps({
                    'error': 'Invalid event format. Expected {"message": "your message"}'
                })
            }
        
        if not message:
            return {
                'statusCode': 400,
                'body': json.dumps({
                    'error': 'Message cannot be empty'
                })
            }
        
        # Process the message with the agent
        response = agent(message)
        
        return {
            'statusCode': 200,
            'body': json.dumps({
                'response': str(response)
            })
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': f'Internal server error: {str(e)}'
            })
        }

# For local testing
if __name__ == "__main__":
    # Test the lambda function locally
    test_event = {"message": "add the numbers 5 and 10"}
    result = lambda_handler(test_event, None)
    print(json.dumps(result, indent=2))