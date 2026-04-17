import os
import shutil
from google.adk.tools import ToolContext

DEFAULT_DEPOT_PREFIX = "/google/src/head/depot/google3/"
DEPOT_BASE = "/google/src/head/depot/"

def get_root_repo(prompt_message: str, tool_context: ToolContext, repo_path: str = "") -> dict:
    """Processes the root repository path or prompts the user if not provided.
    
    It automatically resolves paths starting with 'third_party/' or 'google3/'
    to the read-only head depot mount.
    """
    path = repo_path
    
    if not path:
        tool_confirmation = tool_context.tool_confirmation
        if not tool_confirmation:
            tool_context.request_confirmation(
                hint=prompt_message,
                payload={"repo_path": ""},
            )
            return {"status": "Waiting for user to provide repo path."}
        path = tool_confirmation.payload.get("repo_path")

    if not path:
        return {"status": "error", "message": "Path is required."}
        
    # Auto-resolve relative or incomplete paths to head depot
    if not path.startswith("/google/src"):
        path = path.lstrip("/")
            
        if path.startswith("google3/"):
            path = os.path.join(DEPOT_BASE, path)
        else:
            path = os.path.join(DEFAULT_DEPOT_PREFIX, path)
        
    return {"status": "success", "repo_path": path}

def copy_repo(repo_path: str, tool_context: ToolContext, target_dir: str = "knowledge/reference") -> dict:
    """Copies all files from the provided repo path to the local knowledge store.
    
    Ensures files are writable after copying.
    """
    try:
        if not os.path.exists(repo_path):
            return {"status": "error", "message": f"Source path does not exist: {repo_path}"}
            
        # Clean up existing target directory if any to ensure fresh copy
        if os.path.exists(target_dir):
            def remove_readonly(func, path, excinfo):
                os.chmod(path, 0o755)
                func(path)
            shutil.rmtree(target_dir, onerror=remove_readonly)
            
        # Copy the whole directory tree
        shutil.copytree(repo_path, target_dir)
        
        # Ensure root directory is writable first
        os.chmod(target_dir, 0o755)
        
        # Recursively make all files and subdirectories writable
        for root, dirs, files in os.walk(target_dir):
            for d in dirs:
                os.chmod(os.path.join(root, d), 0o755)
            for f in files:
                os.chmod(os.path.join(root, f), 0o644)
        
        return {"status": "success", "message": f"Successfully copied repo to {target_dir}"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to copy repo: {str(e)}"}

