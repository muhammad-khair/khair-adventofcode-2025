import subprocess
import sys
from pathlib import Path
from typing import List, Optional

def find_day_directories(root_dir: Path) -> List[Path]:
    """Scans for directories starting with 'day' and sorts them numerically."""
    return sorted(
        [d for d in root_dir.iterdir() if d.is_dir() and d.name.startswith("day")],
        key=lambda x: int(x.name[3:]) if x.name[3:].isdigit() else float('inf')
    )

def find_solution_script(day_dir: Path) -> Optional[Path]:
    """Finds the first python script in the directory that is not __init__.py."""
    py_files = [f for f in day_dir.glob("*.py") if f.name != "__init__.py"]
    return py_files[0] if py_files else None

def run_day(script_path: Path, input_path: Path) -> bool:
    """Runs the solution script with the input file. Returns True if successful."""
    cmd = [sys.executable, str(script_path), str(input_path)]
    try:
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            check=True
        )
        print(result.stdout)
        if result.stderr:
            print("  [STDERR]")
            print(result.stderr)
        return True
    except subprocess.CalledProcessError as e:
        print(f"  [FAILED] Script exited with code {e.returncode}")
        print(e.stdout)
        print(e.stderr)
        return False
    except Exception as e:
        print(f"  [ERROR] {e}")
        return False

def main():
    root_dir = Path(__file__).parent
    day_dirs = find_day_directories(root_dir)

    if not day_dirs:
        print("No 'day*' directories found.")
        return

    print(f"Found {len(day_dirs)} day directories.")

    failed_days = []

    for day_dir in day_dirs:
        print(f"\n--- Running {day_dir.name} ---")
        
        script_path = find_solution_script(day_dir)
        if not script_path:
            print(f"  [SKIPPING] No python script found in {day_dir.name}")
            continue
            
        input_file = day_dir / "input.txt"
        if not input_file.exists():
            print(f"  [SKIPPING] input.txt not found in {day_dir.name}")
            continue

        if not run_day(script_path, input_file):
            failed_days.append(day_dir.name)

    if failed_days:
        print(f"\nSummary: {len(failed_days)} days failed: {', '.join(failed_days)}")
        sys.exit(1)
    else:
        print("\nAll days returned successfully.")

if __name__ == "__main__":
    main()
