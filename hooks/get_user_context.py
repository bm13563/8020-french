from pathlib import Path


def get_user_context() -> dict:
    """
    Read the user's personal context from user_context.md.
    Returns the content for lesson personalization.
    """
    context_file = Path(__file__).parent.parent / "user_context.md"

    if not context_file.exists():
        return {"user_context": None}

    content = context_file.read_text().strip()

    # Extract just the "My Context" section if it exists
    if "## My Context" in content:
        context_section = content.split("## My Context", 1)[1].strip()
        # Remove any subsequent sections (starting with ##)
        if "\n## " in context_section:
            context_section = context_section.split("\n## ", 1)[0].strip()

        if context_section:
            return {"user_context": context_section}

    return {"user_context": None}
