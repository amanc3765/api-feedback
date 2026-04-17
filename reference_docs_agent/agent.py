from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from .tools import get_root_repo, copy_repo

# Define the tools using FunctionTool wrapper
tools = [
    FunctionTool(get_root_repo),
    FunctionTool(copy_repo),
]

# Define the Reference Docs Agent
root_agent = LlmAgent(
    model="gemini-flash-latest",
    name="reference_docs_agent",
    description="Copies reference documentation from a local repo to the knowledge store.",
    instruction="""You are the Reference Docs Agent. Your job is to copy API reference documentation from a source repository to the local knowledge store.

Workflow:
1. Use `get_root_repo` to process the path to the source repository. If the user provides a path in the chat (e.g., starting with `google3/` or `third_party/`), pass it directly to `get_root_repo` as the `repo_path` argument to avoid asking for confirmation.
2. Use `copy_repo` with the resolved path returned by `get_root_repo` to copy all files to `knowledge/reference/`.

CRITICAL: Do not attempt to check if the path exists yourself or assume facts. Always use the tools to interact with the file system. If the user provides a path, immediately call `get_root_repo` with that path to skip confirmation.
""",
    tools=tools,
)
