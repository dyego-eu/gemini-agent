import os
from enum import Enum

import click
from dotenv import load_dotenv
from google import genai
from google.genai.types import Content, GenerateContentConfig, Part
from omegaconf import DictConfig, OmegaConf

from tools import assemble_tools, call_function


class Role(str, Enum):
    user = "user"
    model = "model"


def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    return genai.Client(api_key=api_key)


def get_config() -> DictConfig:
    config = OmegaConf.load("conf/config.yaml")
    assert isinstance(config, DictConfig)

    return config


@click.command()
@click.argument("prompt")
@click.option("--verbose", is_flag=True)
def main(prompt: str, verbose: bool):
    load_dotenv()

    client = get_client()
    config = get_config()

    tools = assemble_tools()

    system_prompt = config.system_prompt
    config = GenerateContentConfig(
        system_instruction=system_prompt,
        tools=[tools],
    )

    messages = [
        Content(
            role=Role.user,
            parts=[Part(text=prompt)],
        ),
    ]

    total_prompt_tokens = 0
    total_response_tokens = 0

    for _ in range(20):
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=config,
            )
        except Exception as e:
            print(f"Error: Exception raised when calling LLM: {e}")

        metadata = response.usage_metadata

        assert metadata is not None

        total_prompt_tokens += metadata.prompt_token_count or 0
        total_response_tokens += metadata.candidates_token_count or 0

        for candidate in response.candidates:
            messages.append(candidate.content)

        if response.function_calls:
            for function_call in response.function_calls:
                function_response = call_function(function_call, verbose=verbose)
                function_response.role = Role.user
                messages.append(function_response)
        else:
            break

    print(response.text)
    print()
    if verbose:
        for message in messages:
            print(
                f"{message.role}:\n\t"
                + "\n\t".join(
                    part.text for part in message.parts if part.text is not None
                )
            )
        print(f"Total Prompt tokens: {total_prompt_tokens}")
        print(f"Total Response tokens: {total_response_tokens}")


if __name__ == "__main__":
    main()
