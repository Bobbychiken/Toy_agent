import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


def main() -> None: 

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("No API key detected")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    messages: list[types.Content] = [
    types.Content(role="user", parts=[types.Part(text=args.user_prompt)])
    ]
    for _ in range(20):
        response = client.models.generate_content(model="gemini-2.5-flash",
                                                contents=messages, config=types.GenerateContentConfig(tools=[available_functions], 
                                                system_instruction=system_prompt, temperature=0)       
                                                )
        if response.candidates is None:
            raise RuntimeError("no .candidates found")
        for candidate in response.candidates: 
            messages.append(candidate.content)
        
        function_response_parts = []

        if not response.usage_metadata:
            raise RuntimeError("No data found")
        if response.function_calls: 
            for function_call in response.function_calls: 
                function_call_result = call_function(function_call, args.verbose)
                
                if not function_call_result.parts:
                    raise Exception("no .parts found")
                function_chunk = function_call_result.parts[0]
                function_output = function_chunk.function_response
                if function_output is None: 
                    raise Exception("no function response found")
                
                if function_output.response is None:
                    raise Exception("no response found")
                function_response_parts.append(function_chunk)
                if args.verbose:
                    print(f"-> {function_output.response}")
            messages.append(types.Content(role="user", parts=function_response_parts))
        else: 
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
                print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
                print("Response:")
                print(response.text)
            else:
                print("Response:")
                print(response.text)
            break
    else: 
        print("no success within iteration limit")












if __name__ == "__main__":
    main()