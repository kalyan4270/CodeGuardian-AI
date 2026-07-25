# Shared utilities for review agents.

from __future__ import annotations

from core.llm import complete
from models.state import ReviewState


def build_pr_context(state: ReviewState) -> str:
    """
    Builds the pull request context.

    This function takes a ReviewState object and returns a string representing the pull request context.

    Args:
        state (ReviewState): The ReviewState object.

    Returns:
        str: The pull request context.
    """
    return (
        f"PR Title: {state['pr_title']}\n"
        f"PR Description: {state['pr_description']}\n\n"
        f"Code Changes:\n{state['pr_diff']}"
    )


def run_review_agent(
    state: ReviewState,
    *,
    system_role: str,
    instructions: str,
    temperature: float = 0.3,
    max_tokens: int = 1024,
) -> str:
    """
    Runs a review agent.

    This function takes a ReviewState object, a system role, instructions, temperature, and max tokens, and returns a string representing the review result.

    Args:
        state (ReviewState): The ReviewState object.
        system_role (str): The system role.
        instructions (str): The instructions.
        temperature (float, optional): The temperature. Defaults to 0.3.
        max_tokens (int, optional): The max tokens. Defaults to 1024.

    Returns:
        str: The review result.
    """
    prompt = f"{system_role}\n\n{build_pr_context(state)}\n\n{instructions}"
    return complete(prompt, temperature=temperature, max_tokens=max_tokens)