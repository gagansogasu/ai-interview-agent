import os
from dotenv import load_dotenv, find_dotenv


def get_gemini_api_key():
    """Helper function to load GEMINI_API_KEY from environment or .env file."""
    # First check if already in environment
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        return api_key
    
    # Try multiple methods to find .env file
    possible_paths = []
    
    # Method 1: From current file location (assuming we're in agents/ directory)
    try:
        file_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(file_dir)
        possible_paths.append(os.path.join(project_root, ".env"))
    except:
        pass
    
    # Method 2: From current working directory
    try:
        cwd = os.getcwd()
        # If in ui/ directory, go up one level
        if os.path.basename(cwd) == "ui":
            possible_paths.append(os.path.join(os.path.dirname(cwd), ".env"))
        else:
            possible_paths.append(os.path.join(cwd, ".env"))
    except:
        pass
    
    # Method 3: Try to find .env using find_dotenv
    try:
        found = find_dotenv()
        if found:
            possible_paths.append(found)
    except:
        pass
    
    # Try each path
    for env_path in possible_paths:
        if env_path and os.path.exists(env_path):
            load_dotenv(env_path, override=True)
            api_key = os.environ.get("GEMINI_API_KEY")
            if api_key:
                return api_key
    
    # If still not found, raise error
    raise ValueError("GEMINI_API_KEY environment variable not set. Please create a .env file in the project root with: GEMINI_API_KEY=your-key-here")

