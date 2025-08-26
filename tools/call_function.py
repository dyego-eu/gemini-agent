from google.genai.types import Content, FunctionCall, Part

from functions import (
    get_file_content,
    get_files_info,
    remove_file,
    run_python_file,
    write_file,
)
from main import Role


def call_function(function_call: FunctionCall, verbose=False) -> Content:
    if verbose:
        print(f"Calling function {function_call.name}({function_call.args})")
    else:
        print(f"- Calling function {function_call.name}")

    functions = {
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "get_files_info": get_files_info,
        "write_file": write_file,
        "remove_file": remove_file,
    }

    if function_call.name not in functions:
        return Content(
            role=Role.user,
            parts=[
                Part.from_function_response(
                    name=function_call.name,
                    response={"error": f"unknown function {function_call.name}"},
                )
            ],
        )

    function_result = functions.get(function_call.name)(
        working_directory="calculator/",
        **function_call.args,
    )

    return Content(
        role=Role.user,
        parts=[
            Part.from_function_response(
                name=function_call.name,
                response={"result": function_result},
            )
        ],
    )
