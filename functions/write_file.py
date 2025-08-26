from pathlib import Path


def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_dir = Path(working_directory).absolute()
    full_path = (working_dir / file_path).resolve()

    if not full_path.is_relative_to(working_dir):
        return (
            f'Error: Cannot write "{file_path}" as it is outside the'
            " permitted working directory"
        )

    try:
        with open(full_path, "w") as file:
            file.write(content)

    except Exception as e:
        return f"Error: {str(e)}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
