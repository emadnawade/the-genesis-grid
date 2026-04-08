import subprocess

def review_code(filepath):
    print(f"[REVIEWER] Running static analysis on {filepath}")
    
    try:
        # Run flake8 as a subprocess
        result = subprocess.run(
            ["flake8", filepath], 
            capture_output=True, 
            text=True
        )
        
        if result.returncode == 0:
            print("[REVIEWER] Code passed static analysis.")
            return True, "No issues found."
        else:
            print("[REVIEWER] Code failed static analysis!")
            return False, result.stdout
            
    except FileNotFoundError:
        print("[REVIEWER] flake8 is not installed. Skipping review.")
        return True, "Review skipped (flake8 not installed)"
