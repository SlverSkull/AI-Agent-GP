import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise Exception("No API key given...")

parser = argparse.ArgumentParser(description="Chat")
parser.add_argument("user_prompt", type=str, help="User Prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

client = genai.Client(api_key=api_key)

def main():
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],system_instruction=system_prompt
            )
        )
        metadata = response.usage_metadata
        if metadata == None:
            raise RuntimeError("No metadata found...")

        results = []

        if response.candidates:
            for c in response.candidates:
                messages.append(c.content)

        if args.verbose:
            print(f"User prompt: {args.user_prompt}\nPrompt tokens: {metadata.prompt_token_count}\nResponse tokens: {metadata.candidates_token_count}")

        if not response.function_calls:
            print(response.text)
            return
        else:
            for f in response.function_calls:
                function_call_result = call_function(f, verbose=args.verbose)
                if not function_call_result.parts:
                    raise Exception("Empty parts list...")
                if not function_call_result.parts[0].function_response:
                    raise Exception("Function response is None...")
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Function response.response is None...")
                results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=results))
    print("Failed to complete task in set number of loops...")
    exit(1)

if __name__ == "__main__":
    main()
