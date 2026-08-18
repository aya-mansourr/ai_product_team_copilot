import json

from modules.ai_engine import generate
from modules.json_utils import parse_json_response

def generate_journey(idea, personas):

    prompt = f"""
You are an expert UX researcher and product designer.

Product idea:

{idea}

User personas:

{json.dumps(personas, indent=2)}

Create a detailed user journey for the primary user.

The journey should describe how the primary user discovers,
uses, and completes the main task of the product.

Include:

- primary_user
- journey_goal
- stages
- overall_pain_points
- overall_opportunities

Each stage must contain:

- stage
- user_goal
- user_actions
- touchpoints
- user_thoughts
- emotions
- pain_points
- opportunities

Create between 5 and 7 journey stages.

Return ONLY valid JSON.

IMPORTANT JSON RULES:

1. Use double quotes for all JSON keys.
2. Use double quotes for all string values.
3. Do not use trailing commas.
4. Every array must be properly closed.
5. Every object must be properly closed.
6. Do not write comments.
7. Do not use markdown.
8. Do not use ```json.
9. Do not add explanations before or after the JSON.

Return exactly this structure:

{{
    "primary_user": "",
    "journey_goal": "",
    "stages": [
        {{
            "stage": "",
            "user_goal": "",
            "user_actions": [],
            "touchpoints": [],
            "user_thoughts": [],
            "emotions": [],
            "pain_points": [],
            "opportunities": []
        }}
    ],
    "overall_pain_points": [],
    "overall_opportunities": []
}}
"""

    result = generate(prompt)

    # ----------------------------------------------
    # CLEAN MODEL RESPONSE
    # ----------------------------------------------

    cleaned = result.strip()

    # Remove markdown code fences if model adds them
    if cleaned.startswith("```json"):

        cleaned = cleaned[7:]

    elif cleaned.startswith("```"):

        cleaned = cleaned[3:]

    if cleaned.endswith("```"):

        cleaned = cleaned[:-3]

    cleaned = cleaned.strip()

    # ----------------------------------------------
    # PARSE JSON
    # ----------------------------------------------

    return parse_json_response(result)