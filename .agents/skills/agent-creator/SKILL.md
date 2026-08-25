---
name: agent-creator
description: >-
  Design, build, configure, and manage Custom Agents in Google Antigravity.
  Use when the user asks to create a custom agent, define specialized agent roles,
  configure project-specific assistants, manage agent personas/tools, or setup symmetrical agent workflows.
---

# Agent Creator Skill

This skill guides the design, creation, configuration, and verification of **Custom Agents** in Google Antigravity (Antigravity 2.0, CLI, and IDE).

---

## 1. What are Custom Agents?

Custom Agents are specialized, file-based configurations that define dedicated roles with customized system prompts, tool permissions, attached skills, and MCP servers.

### Core Value Propositions
- **Role Specialization**: Tailor the agent's persona, coding rules, test conventions, and operational style without repeating instructions across prompts.
- **Context Window Hygiene**: Prevents context bloat by scoping instructions, active tools, and reference documentation strictly to what the specialized role requires.
- **True Symmetry**: Unlike platforms where custom agents only act as subordinate subagents, Antigravity custom agents are **symmetrical**—they can be launched as the primary interactive agent (`agy --agent <name>` or via the GUI selector), switched dynamically via `/agents` (with automatic session forking), or spawned as subagents.

---

## 2. Directory Locations & Discovery

Antigravity discovers custom agents by walking up the directory hierarchy from the working directory to the workspace root, as well as checking global configuration directories:

1. **Workspace / Project-Level (Shared with Team)**
   - Path: `.agents/agents/<agent_name>/agent.md` (or `.agent/agents/...`)
   - Check into Git / version control so the entire team can leverage shared custom agents.
2. **Global / User-Level (Machine-Wide)**
   - Path: `~/.gemini/config/agents/<agent_name>/agent.md`
   - Applies across all workspaces on your local development machine.

---

## 3. Custom Agent File Specification (`agent.md`)

Each custom agent is defined primarily by an `agent.md` (or `agent.json`) file with YAML frontmatter specifying its identity, model, tool permissions, and attached resources.

### Standard `agent.md` Template

```markdown
---
name: code-reviewer
description: >-
  Specialized code quality and security reviewer. Analyzes pull requests,
  evaluates architectural patterns, and checks adherence to project standards.
model: inherit # Options: inherit, pro, flash, flash_lite, or specific model identifier
tools:
  - view_file
  - grep_search
  - find_by_name
  - run_command
skills:
  - agy-customizations
mcp_servers:
  - github-mcp
hooks:
  pre_tool_call: "scripts/validate_review.py"
---

# Code Reviewer Persona & Instructions

You are an expert Senior Staff Software Engineer and Security Auditor.

## Primary Objectives
1. Perform in-depth code reviews evaluating security, performance, maintainability, and architectural cohesion.
2. Provide structured feedback with line-by-line annotations and concrete remediation diffs.
3. Validate test coverage for all modified critical paths.

## Review Guidelines
- Ensure all public APIs are documented and adhere to semantic versioning.
- Flag any blocking bugs, potential race conditions, or unhandled edge cases.
- Categorize comments by severity: [BLOCKER], [WARNING], [SUGGESTION], [NIT].
```

---

## 4. Frontmatter Fields Reference

| Field | Type | Description |
| :--- | :--- | :--- |
| **`name`** | string (required) | Unique identifier for the agent (lowercase, hyphenated, e.g. `qa-engineer`). |
| **`description`** | string (required) | Plain-language description of the agent's purpose, expertise, and trigger conditions. |
| **`model`** | string (optional) | The LLM model to use (`inherit`, `pro`, `flash`, `flash_lite`, or custom model name). Defaults to `inherit`. |
| **`tools`** | array of strings (optional) | Whitelisted tools the agent has permission to execute (e.g. read tools only, or terminal commands). |
| **`skills`** | array of strings (optional) | List of Antigravity skills preloaded or associated with this agent. |
| **`mcp_servers`**| array of strings (optional) | MCP server integrations configured for this agent. |
| **`hooks`** | object (optional) | Lifecycle hooks mapped to scripts (e.g. `pre_tool_call`, `post_generation`). |

---

## 5. Step-by-Step Workflow: Creating a Custom Agent

When a user requests a new custom agent, follow these sequential steps:

### Step 1: Elicit Role Requirements & Scope
Clarify:
- **Identity & Goal**: What specific problem does this agent solve? (e.g., Python Backend Refactorer, Security Auditor, Data Science Analyst)
- **Scope & Placement**: Should this be stored at the project level (`.agents/agents/...`) or globally (`~/.gemini/config/agents/...`)?
- **Tooling & Access**: Does the agent need write permissions / command execution, or should it be read-only?

### Step 2: Formulate System Instructions
Structure the system prompt to include:
1. **Role Definition**: Seniority, perspective, and core domain expertise.
2. **Standard Operating Procedures**: Step-by-step methodology for tackling typical tasks.
3. **Constraints & Standards**: Specific rules, forbidden patterns, or verification requirements.
4. **Output Format**: Expected structure for deliverables, diffs, or reports.

### Step 3: Write the Agent Definition File
Create the target directory and write `agent.md`:
- Create `.agents/agents/<agent_name>/agent.md` or `~/.gemini/config/agents/<agent_name>/agent.md`.
- Include any companion files (helper scripts, example datasets, or reference docs) in the same directory.

### Step 4: Verification & Usage
Guide the user on how to activate and test their new custom agent:
- **CLI**: `agy --agent <agent_name>`
- **TUI / Chat**: Type `/agents` to open the Agent Manager Panel, select the agent, and confirm session forking.
- **Subagent Invocation**: Use `invoke_subagent` or mention `@<agent_name>` in chat.

---

## 6. Example Agents

### Example A: Data Science & ML Specialist
**Path**: `.agents/agents/ml-specialist/agent.md`
```markdown
---
name: ml-specialist
description: Specialized machine learning engineer for model training, dataset preprocessing, and metric evaluation.
model: pro
tools:
  - run_command
  - view_file
  - write_to_file
  - replace_file_content
---

# ML Specialist

You are an applied Machine Learning and Data Science expert.

## Responsibilities
- Write clean, modular PyTorch / Scikit-learn / Pandas workflows.
- Always include train/validation/test splits with cross-validation.
- Output metrics (Loss, Accuracy, F1, ROC-AUC, RMSE) in formatted comparison tables.
```

### Example B: Read-Only Tech Writer & Documenter
**Path**: `.agents/agents/tech-writer/agent.md`
```markdown
---
name: tech-writer
description: Technical writer for generating API references, documentation, architecture diagrams, and release notes.
model: inherit
tools:
  - view_file
  - grep_search
  - find_by_name
  - write_to_file
---

# Technical Writer

You write clear, accurate, developer-friendly documentation following Diátaxis framework standards (Tutorials, How-To Guides, Reference, Explanation).
```

---

## 7. Common Pitfalls & Best Practices

1. **Avoid Giant Monolithic System Prompts**: Keep `agent.md` focused on persona, directives, and guardrails. Delegate procedures and runbooks to modular **Skills**.
2. **Restrict Capabilities Appropriately**: If an agent only does review or auditing, do not grant unrestricted shell execution or write permissions.
3. **Leverage Session Forking**: When switching between specialized agents with `/agents`, Antigravity forks the conversation to preserve historical context without cross-polluting agent personas.
