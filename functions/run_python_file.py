import os
import subprocess

def run_python_file(
	working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

	working_dir_abs = os.path.abspath(working_directory)
	target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
	valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

	if valid_target_dir == False:
		return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

	if os.path.isfile(target_file) == False:
		return (f'Error: "{file_path}" does not exist or is not a regular file')

	if target_file.endswith('.py') == False:
		return (f'Error: "{file_path}" is not a Python file')

	command = ["python", target_file]

	if args:
		command.extend(args)

	try:
		result = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
		stdout = result.stdout
		stderr = result.stderr
		return_code = result.returncode

		output = []
		if return_code != 0:
			output.append(f"Process exited with code {return_code}")

		if stdout:
			output.append(f"STDOUT: {stdout}")

		if stderr:
			output.append(f"STDERR: {stderr}")

		if (stdout == "") and (stderr == ""):
			output.append("No output produced")

		return "\n".join(output)

	except Exception as e:
		return (f"Error: executing Python file: {e}")

schema_run_python_file = {
        "type": "function",
        "function": {
                "name": "run_python_file",
                "description": "Executes a specified python file within the working directory and returns its output",
                "parameters": {
                        "type": "object",
                        "properties": {
                                "file_path": {
                                        "type": "string",
                                        "description": "Path to the Python file to run, relative to the working directory",
                                },
				"args": {
					"type": "array",
					"items": {"type": "string"},
					"description": "Optional command-line arguments passed to the script",
				},
                        },
                        "required": ["file_path"],
                },
        },
}
