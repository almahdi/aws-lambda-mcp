# MCP (Model Context Protocol) AWS Lambda Implementation

A comprehensive implementation of the Model Context Protocol (MCP) using AWS Lambda functions, featuring both server and client components for building AI-powered serverless applications.

## Overview

This repository demonstrates a complete MCP implementation with:

- **MCP Server**: An AWS Lambda function that exposes tools through the Model Context Protocol
- **MCP Client**: An AWS Lambda function that consumes MCP tools using an AI agent
- **Infrastructure**: CloudFormation templates and deployment scripts for AWS

The implementation showcases how to build scalable AI applications using serverless architecture with MCP tools that can be consumed by AI agents.

## Project Structure

```
mcp/
├── server/                     # MCP Server Lambda function
│   ├── lambda_function.py      # Server implementation with MCP tools
│   ├── template.yaml          # SAM template for deployment
│   ├── install-packages.ps1   # Install dependencies
│   ├── package.ps1            # Package for deployment
│   ├── cleanup.ps1            # Clean up build artifacts
│   └── .gitignore             # Git ignore rules
├── client/                     # MCP Client Lambda function
│   ├── lambda_function.py      # Client implementation with AI agent
│   ├── install-packages.ps1   # Install dependencies
│   ├── package.ps1            # Package for deployment
│   ├── cleanup.ps1            # Clean up build artifacts
│   └── .gitignore             # Git ignore rules
├── README.md                   # This file
└── LICENSE                     # MIT License
```

## Components

### MCP Server (`server/`)

The MCP server is an AWS Lambda function that implements the Model Context Protocol, exposing various tools that can be called by MCP clients:

**Available Tools:**
- `hello_mcp(name: str)` - Greets users with their name
- `add_numbers(a: int, b: int)` - Adds two numbers
- `roll_dice()` - Returns a random number between 1-6
- `echo_message(message: str)` - Echoes back the provided message

**Key Features:**
- Built using `aws-lambda-powertools` for observability
- Uses `awslabs.mcp-lambda-handler` for MCP protocol implementation
- Deployed with AWS SAM (Serverless Application Model)
- RESTful API endpoint for MCP communication

### MCP Client (`client/`)

The MCP client is an AWS Lambda function that uses an AI agent to interact with MCP tools:

**Key Features:**
- Uses `strands-agents` for AI agent functionality
- Connects to MCP servers via HTTP streaming
- Processes natural language requests and maps them to tool calls
- Returns AI-generated responses based on tool outputs

**Example Usage:**
```json
{
  "message": "add the numbers 5 and 10"
}
```

## Prerequisites

- AWS CLI configured with appropriate permissions
- AWS SAM CLI installed
- PowerShell 5.0 or later
- Python 3.13
- pip package manager

## Deployment

### Server Deployment

1. **Install Dependencies:**
   ```powershell
   cd server
   .\install-packages.ps1
   ```

2. **Package the Application:**
   ```powershell
   .\package.ps1
   ```

3. **Deploy with SAM:**
   ```bash
   sam deploy --guided
   ```

### Client Deployment

1. **Install Dependencies:**
   ```powershell
   cd client
   .\install-packages.ps1
   ```

2. **Update the MCP Server URL:**
   Edit `lambda_function.py` and update the server URL in the `streamablehttp_client` call.

3. **Package the Application:**
   ```powershell
   .\package.ps1
   ```

4. **Deploy to AWS Lambda:**
   Upload the `deployment-package.zip` to your AWS Lambda function.

## Development

### Local Testing

Both components can be tested locally:

**Server Testing:**
```python
# The server exposes tools that can be called via MCP protocol
# Test individual tools in the lambda_function.py
```

**Client Testing:**
```python
# Run the client locally
if __name__ == "__main__":
    test_event = {"message": "add the numbers 5 and 10"}
    result = lambda_handler(test_event, None)
    print(json.dumps(result, indent=2))
```

### Cleanup

To clean up build artifacts:

```powershell
# In either server/ or client/ directory
.\cleanup.ps1
```

## Dependencies

### Server Dependencies
- `aws-lambda-powertools` - AWS Lambda utilities and observability
- `awslabs.mcp-lambda-handler` - MCP protocol implementation for Lambda

### Client Dependencies
- `aws-lambda-powertools` - AWS Lambda utilities and observability
- `strands-agents` - AI agent framework
- `mcp` - Model Context Protocol client library

## API Reference

### Server Endpoint

**POST** `/mcp`
- Content-Type: `application/json`
- Handles MCP protocol requests

### Client Endpoint

**POST** (Lambda function URL or API Gateway)
```json
{
  "message": "Your natural language request"
}
```

**Response:**
```json
{
  "statusCode": 200,
  "body": {
    "response": "AI agent response based on tool execution"
  }
}
```

## Configuration

### Environment Variables

Both Lambda functions can be configured with environment variables for:
- Logging levels
- MCP server endpoints
- AWS service configurations

### Memory and Timeout

- **Server**: 128MB memory, 10-second timeout
- **Client**: Recommended 512MB+ memory for AI processing

## Error Handling

The implementation includes comprehensive error handling:
- Input validation
- MCP protocol error handling
- AWS Lambda error responses
- Graceful degradation for network issues

## Security Considerations

- Use IAM roles with least privilege principles
- Implement input validation and sanitization
- Consider API Gateway authentication for production use
- Monitor CloudWatch logs for security events

## Monitoring

Both components integrate with AWS observability services:
- CloudWatch Logs for application logging
- CloudWatch Metrics for performance monitoring
- AWS X-Ray for distributed tracing (optional)

## Author

**Ali Almahdi** — https://www.ali.ac

## Training Note

This repository is used as part of the training provided by Ali Almahdi. The code and examples are included for teaching and demonstration purposes to students.

## Contributions

No contributions will be accepted for this repository. The content is maintained for training and reference only.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Additional Resources

- [Model Context Protocol Documentation](https://modelcontextprotocol.io/docs)
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/)
- [AWS SAM Documentation](https://docs.aws.amazon.com/serverless-application-model/)
- [AWS Lambda Powertools](https://awslabs.github.io/aws-lambda-powertools-python/)
