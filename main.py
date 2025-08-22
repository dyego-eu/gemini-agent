from enum import Enum
import os
import sys
from dotenv import load_dotenv

import click
from google import genai
from google.genai.types import Content, Part


class Role(str, Enum):
    user = "user"


def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    return genai.Client(api_key=api_key)


@click.command()
@click.argument("prompt")
@click.option("--verbose", is_flag=True)
def main(prompt: str, verbose: bool):
    load_dotenv()

    client = get_client()

    messages = [
        Content(
            role=Role.user,
            parts=[Part(text=prompt)],
        ),
    ]

    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
    )

    metadata = response.usage_metadata

    assert metadata is not None

    print(response.text)
    print()
    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
