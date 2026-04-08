import sys
import json
import os
import traceback
from researcher import synthesize_research
from engineer import generate_code
from reviewer import review_code

def fail_job(job_file, error_message):
    try:
        with open(job_file, 'r') as f:
            data = json.load(f)
    except:
        data = {"job_id": os.path.basename(job_file)}
    
    data["status"] = "failed"
    data["error"] = error_message
    
    failed_path = os.path.join("jobs", "failed", os.path.basename(job_file))
    with open(failed_path, 'w') as f:
        json.dump(data, f, indent=4)
        
    os.remove(job_file)
    print(f"[SWARM] Job failed and moved to {failed_path}")

def complete_job(job_file, output_data):
    try:
        with open(job_file, 'r') as f:
            data = json.load(f)
    except:
        fail_job(job_file, "Corrupt input JSON payload")
        return

    data["status"] = "success"
    data["data"] = output_data
    
    completed_path = os.path.join("jobs", "completed", os.path.basename(job_file))
    with open(completed_path, 'w') as f:
        json.dump(data, f, indent=4)
        
    os.remove(job_file)
    print(f"[SWARM] Job succeeded and moved to {completed_path}")

def process_job(job_file):
    print(f"[SWARM] Waking up to process {job_file}")
    
    try:
        with open(job_file, 'r') as f:
            payload = json.load(f)
    except Exception as e:
        fail_job(job_file, f"Failed to read payload: {str(e)}")
        return

    job_type = payload.get("type")
    topic = payload.get("payload", {}).get("topic", "unknown")
    
    if job_type == "research":
        extracted_data = synthesize_research(topic)
        complete_job(job_file, {"research_summary": extracted_data})
        
    elif job_type == "engineering":
        # 1. Research
        research_data = synthesize_research(topic)
        
        # 2. Local Cortex Engine + Auto-Healer Loop
        max_attempts = 3
        generated_code_path = None
        current_code = None
        error_trace = None
        
        for attempt in range(1, max_attempts + 1):
            print(f"[SWARM] Engineering pass {attempt}/{max_attempts}")
            generated_code_path, current_code = generate_code(topic, research_data, previous_code=current_code, error_trace=error_trace)
            
            if not generated_code_path:
                fail_job(job_file, "Engineer failed to return code from Cortex.")
                return

            passes_review, review_comments = review_code(generated_code_path)
            
            if passes_review:
                print(f"[SWARM] Code passed review on attempt {attempt}!")
                complete_job(job_file, {
                    "generated_file": generated_code_path,
                    "passes_review": True,
                    "review_comments": review_comments,
                    "attempts": attempt
                })
                return
            else:
                print(f"[SWARM] Review failed. Passing stack trace to Healer...")
                error_trace = review_comments
                
        # If we exhausted attempts
        fail_job(job_file, f"Engineering failed after {max_attempts} attempts. Final review: {error_trace}")
        
    else:
        fail_job(job_file, f"Unknown job type: {job_type}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python core.py <path_to_job.json>")
        sys.exit(1)
        
    job_file = sys.argv[1]
    if not os.path.exists(job_file):
        print(f"File not found: {job_file}")
        sys.exit(1)
        
    try:
        process_job(job_file)
    except Exception as e:
        traceback.print_exc()
        fail_job(job_file, f"Internal swarm error: {str(e)}")
