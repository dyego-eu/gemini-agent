from pathlib import Path

from main import get_config


def get_file_content(working_directory: str, file_path: str) -> str:
    config = get_config()

    working_dir = Path(working_directory).absolute()
    full_path = (working_dir / file_path).resolve()

    if not full_path.is_relative_to(working_dir):
        return (
            f'Error: Cannot read "{file_path}" as it is outside the permitted '
            "working directory"
        )

    if not full_path.is_file():
        return f'Error: file not found or is not a regular file: "{file_path}"'

    try:
        with open(full_path, "r") as file:
            output = file.read()
    except Exception as e:
        return f"Error: {str(e)}"

    if len(output) > config.character_limit:
        output = (
            output[: config.character_limit]
            + f"... File {file_path} truncated at"
            + f" {config.character_limit} characters"
        )

    return output
