# Design Document - Reference Docs Agent

## Overview
The Reference Docs Agent is designed to copy API reference documentation from the `google3` repository to a local knowledge store for use by other agents or for manual review. It simplifies the process by reading directly from the mounted head depot rather than crawling web pages.

## Architecture
The agent is built using the Agent Development Kit (ADK) for Python. It consists of a single `LlmAgent` and a set of tools.

### Components
- **Orchestrator**: The ADK framework handles the interaction with the user and tool execution.
- **Reference Docs Agent**: An LLM agent that understands the workflow and calls tools.
- **Tools**:
    - `get_root_repo`: Resolves the source path and handles auto-prefixing.
    - `copy_repo`: Performs the recursive copy and manages file permissions.

## Workflow
1.  **Path Resolution**: The user provides a path (e.g., `third_party/devsite/android/en/reference/kotlin/androidx/media3/ui/compose/`).
2.  **Auto-Prefixing**: The system automatically expands paths starting with `third_party/` or `google3/` to the read-only head depot mount: `/google/src/head/depot/google3/...`.
3.  **Direct Copy**: The resolved directory tree is recursively cloned into the local staging folder: `knowledge/reference/`.
4.  **Permission Management**: All copied files are forced to be writable (`0o644` for files, `0o755` for directories) to enable subsequent processing by other tools or systems.

## Design Decisions
- **Source of Truth**: Using the read-only head depot mount eliminates issues with web crawling (authentication, redirects, dynamic loading).
- **Simplification**: The HTML-to-Markdown conversion step was removed because regex-based heuristics could not guarantee structural parity for complex docs. The agent now operates exclusively on native source HTML.
- **Confirmation Bypass**: If the user provides the path directly in the prompt, the agent skips the UI confirmation payload to reduce chat friction.
