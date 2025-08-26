from pathlib import Path


def remove_file(working_directory: str, file_path: str) -> str:
    working_dir = Path(working_directory).absolute()
    full_path = (working_dir / file_path).resolve()

    if not full_path.is_relative_to(working_dir):
        return (
            f'Error: Cannot remove "{file_path}" as it is outside the'
            " permitted working directory"
        )

    try:
        full_path.unlink(missing_ok=True)

    except Exception as e:
        return f"Error: {str(e)}"

    return f'Successfully removed "{file_path}"'
