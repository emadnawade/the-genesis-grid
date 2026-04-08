import os
from local_cortex import query_local_llm, extract_python_code

def generate_code(topic, research_data, previous_code=None, error_trace=None):
    if previous_code and error_trace:
        print(f"[ENGINEER-HEALER] Auto-healing neural execution for topic: {topic}")
        prompt = f\"\"\"
You are an expert Python engineer. The following code was generated to solve: {topic}
However, the static analyzer found the following errors:

<error>
{error_trace}
</error>

<code>
{previous_code}
</code>

Please rewrite the code to fix these errors. Return ONLY the fixed python code in a ```python ... ``` block.
\"\"\"
    else:
        print(f"[ENGINEER] Neural generation initiated for topic: {topic}")
        prompt = f\"\"\"
You are an expert Python software engineer working autonomously within The Genesis Grid.
Write a python module related to the topic: {topic}

Here is the underlying research fact-sheet context:
{research_data}

Instructions:
- Write complete, robust, and mathematically sound Python code.
- If it's a simulation, write the full simulation logic.
- Include a main block `if __name__ == '__main__':` that prints some outputs.
- DO NOT use markdown outside of the ```python ... ``` block, output ONLY code.
\"\"\"

    llm_response = query_local_llm(prompt)
    
    if not llm_response:
        print("[ENGINEER] Neural link failed. Model produced no response.")
        return None, None
        
    code = extract_python_code(llm_response)
    topic_slug = topic.replace(" ", "_").lower()
    
    out_dir = os.path.join("jobs", "completed_artifacts")
    os.makedirs(out_dir, exist_ok=True)
    
    out_file = os.path.join(out_dir, f"{topic_slug}_module.py")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(code)
        
    print(f"[ENGINEER] Neural synthesis complete. Extracted to {out_file}")
    
    return out_file, code
