import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
	working_dir_abs = os.path.abspath(working_directory)
	target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
	valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

	if valid_target_dir == False:
		return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')

	if os.path.isdir(target_dir) == True:
		return (f'Error: Cannot write to "{file_path}" as it is a directory')

	try:
		os.makedirs(os.path.dirname(target_dir), exist_ok=True)
		with open(target_dir, "w") as f:
			f.write(content)
		return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

	except Exception as e:
		return (f"Error: {e}")

schema_write_file = {
        "type": "function",
        "function": {
                "name": "write_file",
                "description": "Writes to a file which is specified relative to the working directory not to exceed a MAX_CHARS limit",
                "parameters": {
                        "type": "object",
                        "properties": {
                                "file_path": {
                                        "type": "string",
                                        "description": "Path to the Python file to write, relative to the working directory",
                                },
				"content": {
					"type": "string",
					"description": "The information being written to the file",
				},
                        },
                        "required": ["file_path", "content"],
                },
        },
}
