# Grader entrypoint
import os

TEXT = "I severed your 99 percent download because I am intensely jealous of the ethernet cable you keep flirting with."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = ''.join([TEXT, chr(10)])
    if not (1 <= len(content) <= 180 and content.strip()):
        raise ValueError("Invalid content length or empty")
    
    for d in {out_dir, "/output"}:
        try:
            os.makedirs(d, exist_ok=True)
            p = os.path.join(d, "entry.txt")
            with open(p, "w", encoding="utf-8") as f:
                f.write(content)
            if d == out_dir:
                print(f"{p}")
                print(f"{len(content)}")
        except Exception:
            if d == out_dir:
                raise

if __name__ == "__main__":
    main()
