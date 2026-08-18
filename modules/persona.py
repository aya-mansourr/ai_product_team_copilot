import json
from modules.ai_engine import generate
from modules.json_utils import parse_json_response


def generate_personas(idea):

    prompt = f"""
You are an expert UX researcher.

Product idea:

{idea}

Generate 2 realistic user personas.

For each persona include:

- Name
- Age
- Occupation
- Background
- Goals
- Pain points
- Motivations
- Needs
- Technology usage

IMPORTANT:
Return ONLY valid JSON.

Do not use Markdown.
Do not use ```json code fences.
Do not include explanations before or after the JSON.
Use double quotes for JSON keys and string values.
Do not put raw newlines inside JSON string values.
Do not put comments inside the JSON.
The response must be directly parseable by Python json.loads().

Use exactly this structure:

{{
    "personas": [
        {{
            "name": "",
            "age": 0,
            "occupation": "",
            "background": "",
            "goals": [],
            "pain_points": [],
            "motivations": [],
            "needs": [],
            "technology_usage": ""
        }}
    ]
}}
"""

    result = generate(prompt)

    return parse_json_response(result)