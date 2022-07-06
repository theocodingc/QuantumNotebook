"""CLI entry point for Photon Logbook."""

from typing import List


def list_prompts(prompts: List[str]) -> None:
    """Print saved prompts."""
    for idx, prompt in enumerate(prompts, start=1):
        print(f"{idx}. {prompt}")


def add_prompt(prompts: List[str], prompt: str) -> List[str]:
    """Append a new prompt to the list."""
    prompts.append(prompt)
    return prompts


if __name__ == "__main__":
    # placeholder CLI execution
    list_prompts(["Initial log entry pending sync."])
