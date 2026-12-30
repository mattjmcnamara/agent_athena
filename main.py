import os
import argparse
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_functions import available_functions
from call_functions import call_function

def main():
	load_dotenv()
	api_key = os.environ.get("OPENROUTER_API_KEY")
	print("Hello from Athena!")

	if api_key == None:
		raise RuntimeError("InsertHelpfulMessage")

	client = OpenAI(
		base_url="https://openrouter.ai/api/v1",
		api_key=api_key,
	)

	parser=argparse.ArgumentParser(description="Chatbot")
	parser.add_argument("user_prompt", type=str, help="User prompt")
	parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
	args = parser.parse_args()

	messages = [
		{"role": "system", "content": system_prompt},
		{"role": "user", "content": args.user_prompt},
	]

	for i in range(20):
		response = client.chat.completions.create(
			model="openrouter/free",
			messages=messages,
			tools=available_functions,
		)

		usage = response.usage

		if args.verbose == True:
			if usage == None:
				raise RuntimeError("Request has no usage!")
			else:
				print(f"User prompt: {args.user_prompt}")
				print(f"Prompt tokens: {response.usage.prompt_tokens}")
				print(f"Response tokens: {response.usage.completion_tokens}")
				print("Response:")

		message = response.choices[0].message
		messages.append(message)

		if message.tool_calls:
			for tool_call in message.tool_calls:
				result_message = call_function(tool_call, args.verbose)

				if result_message["content"] == "":
					raise Exception("Error: content is empty")

				if args.verbose == True:
					print(f"-> {result_message['content']}")

				messages.append(result_message)

		else:
			print(message.content)
			break

	else:
		print("Athena is having trouble with her programming")
		sys.exit(1)

if __name__ == "__main__":
    main()
