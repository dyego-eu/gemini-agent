from google.genai.types import Tool

from .schemas import (
    get_file_contents_schema,
    get_files_info_schema,
    remove_file_schema,
    run_python_file_schema,
    write_file_schema,
)


def assemble_tools() -> Tool:
    return Tool(
        function_declarations=[
            get_file_contents_schema,
            get_files_info_schema,
            write_file_schema,
            run_python_file_schema,
            remove_file_schema,
        ]
    )
