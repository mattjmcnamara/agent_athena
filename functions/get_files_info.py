import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
	working_dir_abs = os.path.abspath(working_directory)
	target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
	valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
	is_this_directory = os.path.isdir(target_dir)

	if valid_target_dir == False:
		return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

	if is_this_directory == False:
		return (f'Error: "{directory}" is not a directory')

	total_file_info = ""

	for file in os.listdir(target_dir):
		file_name: str = file
		file_size: int = os.path.getsize(os.path.join(target_dir, file))
		is_file_dir: bool = os.path.isdir(os.path.join(target_dir, file))
		total_file_info = (f"{total_file_info}{file_name}: file_size={file_size}, is_dir={is_file_dir} \n")

	return total_file_info

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
