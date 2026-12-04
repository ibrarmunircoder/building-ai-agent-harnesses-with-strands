from mcp.client.streamable_http import streamable_http_client
from strands import Agent
from strands.tools.mcp import MCPClient
from strands.models.ollama import OllamaModel
from strands.vended_tools import read, edit, shell

# Connect to the AWS MCP server (streamable HTTP)
aws_mcp = MCPClient(
    lambda: streamable_http_client("https://aws-mcp.us-east-1.api.aws/mcp")
)

ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="qwen3:1.7b",  
)

SYSTEM_PROMPT = """You are a coding assistant with AWS expertise.
Use the AWS MCP tools to look up documentation, architecture patterns,
and service details when answering questions about building on AWS.
Be concise and actionable in your recommendations."""

agent = Agent(
    model=ollama_model,
    tools=[aws_mcp, read, edit, shell],
    system_prompt=SYSTEM_PROMPT,
)

agent("I need to build a serverless FastAPI backend with authentication "
      "and file uploads. What AWS services should I use and how should "
      "I architect this?")