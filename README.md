# Building AI Agent Harnesses with Strands Agents

A hands-on learning repository documenting my journey in designing, building, controlling, evaluating, and deploying AI agent systems using the **Strands Agents SDK** and **Amazon Bedrock AgentCore**.

The focus of this course is understanding how to build production-oriented AI agents by combining LLMs, tools, context management, memory, orchestration, and evaluation.

## Overview

This repository covers the fundamental concepts and practical implementation of AI agent engineering, from building a basic agent harness to exploring multi-agent architectures and cloud deployment.

Rather than relying solely on prompts, I explored how to engineer the surrounding infrastructure that makes AI agents reliable, controllable, stateful, and capable of executing multi-step workflows.

## Technologies & Tools

- **Agent Framework:** Strands Agents SDK
- **Programming Language:** Python
- **LLM Providers:** Amazon Bedrock, Ollama
- **Agent Runtime:** Amazon Bedrock AgentCore
- **Tool Integration:** MCP (Model Context Protocol)
- **Agent Capabilities:** Agent Skills, Plugins, Hooks, Steering
- **Memory & Context:** Session Management, Context Engineering
- **Evaluation:** Strands Evals, Trajectory Evaluation, Multi-turn Evaluation

## Course Modules & Practical Learning

### 1. Agent Fundamentals

Learned how AI agents operate internally and how to construct an agent harness from first principles.

- Understanding the agent architecture and agent execution loop.
- Integrating different LLM providers into Strands Agents.
- Connecting external tools using MCP.
- Implementing callbacks and streaming responses.
- Understanding the relationship between models, tools, and the agent runtime.

### 2. Agent Control

Explored mechanisms for controlling agent behavior and extending agent capabilities.

- Implementing hooks to intercept and control agent execution.
- Extending agents using plugins and reusable skills.
- Understanding agent steering and workflow control.

### 3. Memory & Context Engineering

Learned how to manage conversation history, maintain relevant context, and support stateful agent interactions.

- Understanding context windows and token limitations.
- Implementing context engineering strategies.
- Managing conversation history and session state.
- Exploring context compression and tool-result truncation.
- Understanding persistent memory and session managers.
- Maintaining conversation continuity across multiple interactions.

### 4. Multi-Agent Systems

Explored different architectural patterns for coordinating multiple specialized agents.

- **Agents-as-Tools:** Using specialized agents as tools within a parent agent.
- **Graph Workflows:** Defining structured execution flows with dependencies and controlled execution order.
- **Agent Swarms:** Coordinating multiple agents to solve complex tasks collaboratively.
- Understanding task delegation, agent specialization, and orchestration strategies.

### 5. Agent Evaluation & Production Deployment

Explored how to evaluate agent behavior and prepare agent systems for production environments.

- Evaluating agent responses and task completion.
- Understanding trajectory-based evaluation.
- Implementing multi-turn agent evaluation.
- Measuring helpfulness and goal success rates.
- Exploring telemetry and trace-based evaluation.
- Understanding session management and persistent state in cloud environments.
- Exploring deployment using Amazon Bedrock AgentCore.

## Hands-on Projects & Experiments

### Customer Service Agent

Built a customer service agent for an online electronics store using Strands Agents and Python.

**Agent capabilities:**
- Retrieve customer information using a customer lookup tool.
- Retrieve customer order history.
- Process customer refund requests.
- Interact with users through multi-step conversations.
- Apply behavioral instructions to control agent responses.
- Use tools to retrieve information rather than repeatedly asking users for the same details.

**Technical concepts explored:**
- Custom tool integration.
- Agent Skills.
- Steering handlers.
- Behavioral constraints.
- Session state and conversation context.
- Local LLM integration using Ollama.

## Key Learning Outcomes

By completing this course, I developed a deeper understanding of:

- Designing AI agent harnesses beyond basic LLM prompting.
- Building tool-enabled and stateful AI agents.
- Controlling agent behavior through hooks, skills, and steering.
- Managing conversation context and memory.
- Designing multi-agent orchestration architectures.
- Evaluating agent performance using automated evaluation techniques.
- Understanding the infrastructure required to run AI agents in production.

## Learning Resources

- [Strands Agents Documentation](https://strandsagents.com/)
- [Amazon Bedrock AgentCore Documentation](https://docs.aws.amazon.com/bedrock-agentcore/)
- [Model Context Protocol](https://modelcontextprotocol.io/)

## Certification

![certificate](./certificate.png)

---

**Focus:** AI Agent Engineering | Agent Harnesses | Strands Agents | Python | Amazon Bedrock | Multi-Agent Systems | Context Engineering | Agent Evaluation

