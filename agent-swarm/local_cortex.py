import requests
import json
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:7b"

def query_local_llm(prompt):
    print(f"[CORTEX] Initiating neural link to local '{MODEL_NAME}' model...")
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "")
    except requests.exceptions.RequestException as e:
        print(f"[CORTEX] Error connecting to Ollama: {e}")
        return None

def extract_python_code(llm_output):
    """
    Tries to extract python code blocks from the neural response.
    If none found, returns the raw text.
    """
    pattern = r"```python(.*?)```"
    matches = re.finditer(pattern, llm_output, re.DOTALL)
    code_blocks = [match.group(1).strip() for match in matches]
    
    if code_blocks:
        return "\n".join(code_blocks)
    return llm_output.strip()
