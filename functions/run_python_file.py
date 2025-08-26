import subprocess
from pathlib import Path
from time import sleep


def run_python_file(working_directory: str, file_path: str, args=[]) -> str:
    sleep(3)

    working_dir = Path(working_directory).absolute()
    full_path = (working_dir / file_path).resolve()

    if not full_path.is_relative_to(working_dir):
        return (
            f'Error: Cannot execute "{file_path}" as it is outside the permitted '
            "working directory"
        )

    if full_path.suffix != ".py":
        return f'Error: "{file_path}" is not a Python file.'

    if not full_path.exists():
        return f'Error: File "{file_path}" not found.'

    try:
        print(" ".join(["python", str(full_path), *args]))
        completed_process = subprocess.run(
            ["python", str(full_path), *args],
            capture_output=True,
        )
    except Exception as e:
        return f"Error: executing Python file: {e}"

    output = (
        f"STDOUT:\n{completed_process.stdout.decode('utf-8')}\n\n"
        f"STDERR:\n{completed_process.stderr.decode('utf-8')}"
    )
    if completed_process.returncode != 0:
        output += f"\n\nProcess exited with code {completed_process.returncode}"

    if output == "":
        return "No output produced."

    return output
