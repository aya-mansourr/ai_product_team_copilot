import json
import re


def parse_json_response(result):
    """
    Safely parse JSON returned by the AI.

    Handles:
    - Markdown code fences
    - Extra text before/after JSON
    - Whitespace
    - Common control characters inside JSON strings
    """

    if result is None:
        raise ValueError("AI returned None.")

    if not isinstance(result, str):
        raise ValueError(
            f"Expected AI response to be a string, "
            f"got {type(result).__name__}."
        )

    result = result.strip()

    if not result:
        raise ValueError("AI returned an empty response.")

    # --------------------------------------------------
    # Remove markdown code fences
    # --------------------------------------------------

    result = re.sub(
        r"```json\s*",
        "",
        result,
        flags=re.IGNORECASE
    )

    result = re.sub(
        r"```\s*",
        "",
        result
    )

    result = result.strip()

    # --------------------------------------------------
    # Find the JSON object
    # --------------------------------------------------

    start = result.find("{")
    end = result.rfind("}")

    if start == -1 or end == -1 or end <= start:
        raise ValueError(
            "AI response does not contain a JSON object."
        )

    json_text = result[start:end + 1]

    # --------------------------------------------------
    # First parsing attempt
    # --------------------------------------------------

    try:
        return json.loads(json_text)

    except json.JSONDecodeError:
        pass

    # --------------------------------------------------
    # Repair unescaped control characters
    # --------------------------------------------------

    repaired = []

    inside_string = False
    escaped = False

    for char in json_text:

        # Handle escaped characters
        if escaped:

            repaired.append(char)
            escaped = False
            continue

        if char == "\\":
            repaired.append(char)
            escaped = True
            continue

        # Detect string boundaries
        if char == '"':
            inside_string = not inside_string
            repaired.append(char)
            continue

        # Replace raw control characters inside strings
        if inside_string:

            if char == "\n":
                repaired.append("\\n")
                continue

            if char == "\r":
                repaired.append("\\r")
                continue

            if char == "\t":
                repaired.append("\\t")
                continue

        repaired.append(char)

    repaired_text = "".join(repaired)

    # --------------------------------------------------
    # Second parsing attempt
    # --------------------------------------------------

    try:

        return json.loads(repaired_text)

    except json.JSONDecodeError as e:

        # Show a useful section around the error
        start_context = max(
            0,
            e.pos - 150
        )

        end_context = min(
            len(repaired_text),
            e.pos + 150
        )

        context = repaired_text[
            start_context:end_context
        ]

        raise ValueError(
            "AI returned invalid JSON.\n\n"
            f"JSON error: {e}\n\n"
            f"Problem area:\n{context}"
        ) from e