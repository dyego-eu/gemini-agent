from pathlib import Path


def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_dir = Path(working_directory).absolute()
    full_path = (working_dir / directory).absolute()

    if not full_path.is_relative_to(working_dir):
        return (
            f'Error: Cannot list "{directory}" as it is outside the permitted '
            "working directory"
        )

    if not full_path.is_dir():
        return f'Error: "{directory}" is not a directory'

    output = ""
    try:
        for file in full_path.glob("*"):
            file_name = file.name
            is_dir = file.is_dir()
            file_size = file.stat().st_size
            output += f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}\n"

    except Exception as e:
        return f"Error: {str(e)}"

    return output

    return str(full_path)
