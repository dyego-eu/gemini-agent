from google.genai.types import FunctionDeclaration, Schema, Type

get_file_contents_schema = FunctionDeclaration(
    name="get_file_content",
    description=("Opens up a given file and reads its contents"),
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description="The path to the file whose contents we want to read",
            ),
        },
    ),
)


get_files_info_schema = FunctionDeclaration(
    name="get_files_info",
    description=(
        "Lists files in the specified directory along with their sizes,"
        " constrained to the working directory."
    ),
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "directory": Schema(
                type=Type.STRING,
                description=(
                    "The directory to list files from, relative to the"
                    " working directory. If not provided, lists files"
                    " in the working directory itself."
                ),
            ),
        },
    ),
)


write_file_schema = FunctionDeclaration(
    name="write_file",
    description="Writes content into a given file",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description=(
                    "The path to the file in which we will be writing the content"
                ),
            ),
            "content": Schema(
                type=Type.STRING,
                description="Contents that should be written into the file",
            ),
        },
    ),
)


remove_file_schema = FunctionDeclaration(
    name="remove_file",
    description="Removes a given file",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description=("The path to the file in which we will be removed"),
            ),
        },
    ),
)


run_python_file_schema = FunctionDeclaration(
    name="run_python_file",
    description=(
        "Executes a python file and gets STDOUT and STDERR results."
        " A delay of 3s is implemented to prevent multiple calls to this function"
    ),
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description=(
                    "Path to the python file that will be executed."
                    " The file must exist and it must end in .py"
                ),
            ),
        },
    ),
)
