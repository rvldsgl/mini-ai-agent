import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai

def parse_args():
    parser = argparse.ArgumentParser(
        description="Call Gemini with a required prompt and optional --verbose."
    )
    parser.add_argument("prompt", nargs="?", help="User prompt to send to the model.")
    parser.add_argument("--verbose", action="store_true", help="Print debug info (prompt + token usage).")
    args = parser.parse_args()

    if not args.prompt:
        print('Error: You must provide a prompt.\nUsage: uv run main.py "your prompt here" [--verbose]')
        sys.exit(1)
    return args

def main():
    args = parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY is not set in environment.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=args.prompt
    )

    if args.verbose:
        # token usage mungkin belum tersedia di google-genai → fallback N/A
        prompt_tokens = "N/A"
        resp_tokens = "N/A"
        usage = getattr(response, "usage", None)
        if usage is not None:
            prompt_tokens = getattr(usage, "prompt_token_count", prompt_tokens)
            resp_tokens   = getattr(usage, "candidates_token_count", resp_tokens)

        print(f"User prompt: {args.prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {resp_tokens}")

    print(response.text)

if __name__ == "__main__":
    main()
