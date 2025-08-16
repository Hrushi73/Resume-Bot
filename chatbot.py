import json
import subprocess
import sys
import os


def get_ollama_path():
    """Get the correct Ollama path for Windows."""
    # Check if ollama is in PATH
    if os.system("ollama --version >nul 2>&1") == 0:
        return "ollama"

    # Check default Windows installation path
    default_path = os.path.expanduser("~/AppData/Local/Programs/Ollama/ollama.exe")
    if os.path.exists(default_path):
        return default_path

    # Check Program Files
    program_files_path = "C:/Program Files/Ollama/ollama.exe"
    if os.path.exists(program_files_path):
        return program_files_path

    return None


def check_model_availability(ollama_path, model_name="phi3"):
    """Check if the specified model is available."""
    try:
        result = subprocess.run(
            [ollama_path, "list"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )

        if result.returncode == 0:
            available_models = result.stdout.lower()
            if model_name.lower() in available_models:
                return True
            else:
                print(f"Model '{model_name}' not found. Available models:")
                print(result.stdout)
                return False
        else:
            print(f"Failed to list models: {result.stderr}")
            return False

    except Exception as e:
        print(f"Error checking model availability: {e}")
        return False


def load_profile(profile_path="Profile.json"):
    """Load profile from JSON file with error handling."""
    try:
        with open(profile_path) as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Profile file '{profile_path}' not found.")
        print("Please ensure the Profile.json file exists in the current directory.")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in profile file: {e}")
        sys.exit(1)


def generate_answer(question: str, profile: dict, model_name="phi3") -> str:
    """Generate an answer using the local Ollama model."""
    # Get Ollama path
    ollama_path = get_ollama_path()
    if not ollama_path:
        print("Error: Ollama not found. Please ensure Ollama is installed.")
        print("Download from: https://ollama.ai/")
        return "I apologize, but Ollama is not available on this system."

    # Check if model is available
    if not check_model_availability(ollama_path, model_name):
        print(f"\nTo install the {model_name} model, run:")
        print(f"{ollama_path} pull {model_name}")
        return f"I apologize, but the {model_name} model is not available. Please install it first."

    prompt = f"""
    You are a job applicant filling out screening questions.
    Use ONLY the profile below to answer.

    Profile: {json.dumps(profile, indent=2)}

    Question: {question}
    Answer in a short, less 5 to 10 words:
    """

    try:
        # Call local Ollama model with proper encoding handling
        result = subprocess.run(
            [ollama_path, "run", model_name],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,  # Increased timeout for Windows
        )

        if result.returncode != 0:
            print(
                f"Warning: Ollama command failed with return code {result.returncode}"
            )
            if result.stderr:
                print(f"Error: {result.stderr}")
            return "I apologize, but I'm unable to generate a response at the moment."

        return result.stdout.strip()

    except FileNotFoundError:
        print("Error: Ollama is not installed or not in PATH.")
        print("Please install Ollama from https://ollama.ai/")
        return "I apologize, but Ollama is not available on this system."
    except subprocess.TimeoutExpired:
        print("Error: Ollama command timed out.")
        return "I apologize, but the response generation timed out."
    except Exception as e:
        print(f"Unexpected error: {e}")
        return "I apologize, but an unexpected error occurred."


def main():
    """Main function to run the chatbot example."""
    # Load profile
    profile = load_profile()

    # Get Ollama path and check availability
    ollama_path = get_ollama_path()
    if not ollama_path:
        print("❌ Ollama not found!")
        print("Please ensure Ollama is installed and running.")
        print("Download from: https://ollama.ai/")
        return

    print(f"✅ Ollama found at: {ollama_path}")

    # Check available models
    print("\n🔍 Checking available models...")
    if check_model_availability(ollama_path, "phi3"):
        model_name = "phi3"
        print(f"✅ Using model: {model_name}")
    else:
        print("❌ No suitable models found.")
        print("To install a model, run: ollama pull phi3")
        return

    # Example usage
    question = "testing frameworks used"
    print(f"\n🤖 Generating answer for: {question}")
    answer = generate_answer(question, profile, model_name)
    print(f"📝 Answer: {answer}")


if __name__ == "__main__":
    main()
