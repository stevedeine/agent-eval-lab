"""Make one Claude API call and print the reply.

The key is read from the ANTHROPIC_API_KEY environment variable.
It must never be written in this file.
"""

import os
import sys

import anthropic

MODEL = "claude-haiku-5-5"  # small model, to keep test calls cheap


def main() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is not set. See the README for how to set it.")

    client = anthropic.Anthropic()  # picks up ANTHROPIC_API_KEY by itself

    try:
        message = client.messages.create(
            model=MODEL,
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": "In two sentences, what is an agent eval?",
                }
            ],
        )
    except anthropic.AuthenticationError:
        sys.exit("The API rejected the key. Check that it was copied in full.")
    except anthropic.APIStatusError as error:
        sys.exit(f"The API returned an error ({error.status_code}): {error.message}")
    except anthropic.APIConnectionError:
        sys.exit("Could not reach the API. Check your internet connection.")

    for block in message.content:
        if block.type == "text":
            print(block.text)

    usage = message.usage
    print(f"\n[{message.model}: {usage.input_tokens} tokens in, {usage.output_tokens} out]")


if __name__ == "__main__":
    main()
