# 🤖 AI SDLC Copilot

An AI-powered Software Development Life Cycle (SDLC) assistant built using **LangGraph**, **LangChain**, and **Pydantic**. The system orchestrates multiple AI agents to transform a high-level project idea into structured software design artifacts, following a complete backend SDLC workflow.

---

## 🚀 Overview

AI SDLC Copilot automates the early phases of software development by coordinating specialized AI agents. Each agent has a well-defined responsibility and produces structured outputs using **Pydantic**, enabling downstream agents to consume reliable, typed data.

Instead of manually writing requirements, architecture, database design, APIs, and implementation plans, users only provide a project idea.

The system generates:

- Functional & Non-Functional Requirements
- Software Architecture
- Database Design
- API Design
- Backend Implementation Blueprint
- Technical Review

---

# 🏗️ Workflow

```
                Project Idea
                      │
                      ▼
            Requirement Agent
                      │
                      ▼
           Architecture Agent
                      │
                      ▼
         Database Design Agent
                      │
                      ▼
            API Design Agent
                      │
                      ▼
           Developer Agent
                      │
                      ▼
            Reviewer Agent
                      │
          ┌───────────┴───────────┐
          │                       │
      APPROVED               REJECTED
          │                       │
          │                       ▼
          └──────────── Developer Agent
```

The reviewer validates the generated implementation against the design documents. If rejected, the workflow loops back to the Developer Agent until the implementation satisfies the review criteria.

---

# 🧠 AI Agents

## 1. Requirement Agent

Responsible for converting the project idea into structured software requirements.

Produces:

- Functional Requirements
- Non-Functional Requirements
- User Stories
- Assumptions

---

## 2. Architecture Agent

Designs the overall software architecture.

Produces:

- System Overview
- High-Level Architecture
- Architecture Style
- Technology Stack
- Components
- Component Interactions
- Scalability Considerations
- Security Considerations
- Database Recommendation
- API Strategy
- Deployment Recommendation

---

## 3. Database Design Agent

Designs the persistence layer.

Produces:

- Database Selection
- Entities
- Relationships
- Index Strategy
- Constraints
- Scalability Recommendations

---

## 4. API Design Agent

Designs the REST API layer.

Produces:

- REST Endpoints
- HTTP Methods
- Request Payloads
- Response Payloads
- Validation Rules
- Authentication Strategy
- Error Handling Strategy

---

## 5. Developer Agent

Generates a structured backend implementation blueprint.

Produces:

- Project Structure
- Folder Structure
- Modules
- Domain Models
- Repository Layer
- Service Layer
- Controller Layer
- Validation Strategy
- Exception Handling
- Security Strategy
- Logging Strategy
- Future Improvements

> **Note**
> This project generates an implementation plan, not complete Java source code.

---

## 6. Reviewer Agent

Performs an architectural and implementation review.

Evaluates:

- Requirement Coverage
- Architecture Compliance
- Database Consistency
- API Consistency
- SOLID Principles
- Layered Architecture
- Validation
- Security
- Error Handling
- Scalability

Returns:

- Approval Status
- Review Summary
- Issues Found
- Suggested Improvements

---

# 🛠️ Tech Stack

| Technology | Purpose                              |
|------------|--------------------------------------|
| Python     | Programming Language                 |
| LangGraph  | Multi-Agent Workflow Orchestration   |
| LangChain  | LLM Abstraction                      |
| Ollama     | Local LLM Execution                  |
| Pydantic   | Structured Input & Output Validation |
| TypedDict  | Shared Workflow State                |
| VS Code    | Development Environment              |

---

# 📂 Project Structure

```
ai-sdlc-copilot/
│
├── src/
│   ├── agents/
│   ├── prompts/
│   ├── graphs/
│   ├── states/
│   ├── llm/
│   ├── pydantic_schemas/
│   ├── utils/
│   └── main.py
│
├── requirements.txt
├── .env
└── README.md
```

---

# 📌 Key Features

- Multi-Agent Architecture
- LangGraph Workflow
- Conditional Graph Routing
- Reviewer Feedback Loop
- Modular Project Structure
- Structured Outputs using Pydantic
- Strongly Typed Workflow State
- Local LLM Support (Ollama)
- Reusable BaseAgent Abstraction
- Prompt-Driven Agent Design

---

# 🔄 Workflow State

The project maintains a shared workflow state that is updated after each agent execution.

Example state includes:

- Project Idea
- Requirements
- Architecture
- Database Design
- API Design
- Generated Implementation Plan
- Reviewer Feedback
- Review Count

Each artifact is represented using a dedicated **Pydantic model**, providing type safety and a clear contract between agents.

---

# ▶️ Running the Project

Clone the repository:

```bash
git clone <your-repository-url>
cd ai-sdlc-copilot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Ollama:

```bash
ollama serve
```

Run the project:

```bash
python -m src.main
```

Example input:

```
Build a Library Book Management System where librarians can manage books and users can borrow and return books.
```

---

# 🎯 Learning Outcomes

This project demonstrates:

- Agentic AI Design
- LangGraph State Management
- Multi-Agent Collaboration
- Conditional Workflow Routing
- Pydantic Structured Outputs
- AI Workflow Orchestration
- Modular Software Design
- Prompt Engineering
- Local LLM Integration

---


# 📄 License

This project is intended for educational and portfolio purposes.