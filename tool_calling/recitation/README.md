# Recitation: Hands on MCP Server Setup

Welcome to the MCP recitation! This is a practical introduction to the Model COntext Protocol - a standard that lets LLM agents safely and reliably call tools in a structued way. 


# Learning Objectives:
After completing this recitation, students should be able to:
* set up simple MCP server and client
* learn to connect to custom MCP server 
* learn to connect to existing MCP servers


# Overview:
This recitation will walk through how to set up a simple MCP server and client. 
`mcp_server.py` is a backend service that exposes user management tools (get profile, list all users)
`mcp_client.py` is an interactive chat interface where you talk to an LLM Agent that can call those tools

The MCP client (mcp_client.py) starts a workflow that repeatedly:
* prompts the human for input
* sends the input to LLM Agent
* streams the agent's response
* let's the agent call MCP tools 
* terminates when user types ("exit", "quit", "q")

# Getting Started
run: in terminal `uv run mcp_client.py`

The mcp client ruins a look that:
* Asks you for a prompt ("Who is Alice?")
* Sends your prompt to an LLM Agent
* Agent reads available tools and decides if it needs them
* Agent calls tools
* Repsonse is streanmed back to you
* Loop repeats until you quit chat interface


Reference Links
* mcp servers to experiment with: https://mcpservers.org/remote-mcp-servers
* github mcp server: https://github.com/github/github-mcp-server
* creating personal access token: https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/enterprise-configuration

# Getting Started
To get started, you need to:
* create .env file and add  openai api key
    * github personal access token (https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/enterprise-configuration). 
  * openai api key
  * `OPENAI_API_KEY="sk-..."`
  * `GITHUB_PAT="github_pat...`
* to run: `uv run mcp_client.py`
* to exit chat: `q` or `quit` or `exit`

Inside mcp_client.py try (1) local mcp server and then also try (2) connecting to github mcp server.

For example, you can ask local mcp server:
"who are all available users and what are their id_num?"

For example, you can ask github mcp server:
"What is my github username?"



