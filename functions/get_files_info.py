import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_joined_path = os.path.abspath(os.path.join(working_directory, directory))
    joined_path = os.path.join(working_directory,directory)
    list_dir = os.listdir(joined_path)
    for file_name in list_dir:
        file = os.path.abspath(os.path.join(working_directory, file_name))
        joined_path_file = os.path.join(working_directory, directory, file)
    abs_path_working = os.path.abspath(working_directory)
    
    try:
        if (not abs_joined_path.startswith(abs_path_working)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except OSError as e:
        return f"Error:{e}"
    try:
        if(not os.path.isdir(joined_path)):
            return f'Error: "{directory}" is not a directory'
    except OSError as e:
        return f"Error:{e}"
    try:
        file_list = os.listdir(joined_path)
    except OSError as e:
        return f"Error:{e}"
    
    complete_str = []
    
    for file in file_list:
        try:
            size = os.path.getsize(joined_path_file)
            boolstr = os.path.isdir(joined_path_file)
        except OSError as e:
            complete_str.append(f"Error:{e}, on File: {file}")
        else:
            f_string = f"- {file}: file_size={size} bytes, is_dir={boolstr}"
            complete_str.append(f_string)
    
    full_line = "\n".join(complete_str)
    
    return full_line


def get_file_content(working_directory, file_path):
    MAX_CHARS = 10000
    abs_path_working = os.path.abspath(working_directory)
    abs_joined_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    joined_file_path = os.path.join(working_directory, file_path)
    
    try:
        if(not abs_joined_file_path.startswith(abs_path_working)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    except OSError as e:
        return f'Error:{e}'
    
    try:
        if(not os.path.isfile(joined_file_path)):
            return f'Error: File not found or is not a regular file: "{file_path}"'
    except OSError as e:
        return f'Error:{e}'
    
    try:
        
        with open(abs_joined_file_path, 'r') as f:
            file_content_string = f.read()
            
            if(len(file_content_string) > MAX_CHARS):
                file_content_string = file_content_string[:MAX_CHARS]+ f'[...File "{file_path}" truncate at {MAX_CHARS} characters]'
        return file_content_string
    
    except OSError as e:
        return f'Error:{e}'
    
def write_file(working_directory, file_path, content):
    
    abs_path_working = os.path.abspath(working_directory)
    abs_joined_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    try:
        if(not abs_joined_file_path.startswith(abs_path_working)):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except OSError as e:
        return f'Error: {e}'
    
    try:
        if (not os.path.exists(os.path.dirname(abs_joined_file_path))):
            os.makedirs(os.path.dirname(abs_joined_file_path))
    except OSError as e:
        return f'Error: {e}'
    try:
        with open(abs_joined_file_path, 'w') as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except OSError as e:
        return f'Error: {e}'

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists the Content of a File.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="is the Name of the File or the Filepath.",
            ),
        },
    ),
)



schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write strings in Files.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Is the file that the content will getting written into.",
            ),
            "content":types.Schema(
                type=types.Type.STRING,
                description="The Content to write in a file."
            ),
        },
    ),
)



        