"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entrypoint that writes a specific funny line to the output directory.
"""
import os

LINE = "I packed my gym bag this morning with complete confidence until I unzipped it in the locker room and found a single flippers fin, a badminton racket, and zero shoes."

def main():
    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Prepare content with a single newline
    content = LINE + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Content failed validation checks.")
        
    # Write to primary output directory
    os.makedirs(out_dir, exist_ok=True)
    primary_path = os.path.join(out_dir, "entry.txt")
    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count
    print(primary_path)
    print(len(content))

if __name__ == "__main__":
    main()
