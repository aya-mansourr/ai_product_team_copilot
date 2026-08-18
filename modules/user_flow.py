import json

from modules.ai_engine import generate
from modules.json_utils import parse_json_response

def generate_user_flow(idea, personas, journey):

    prompt = f"""
You are an expert UX designer and product architect.

We are designing this digital product:

PRODUCT IDEA:
{idea}

USER PERSONAS:
{json.dumps(personas, indent=2)}

USER JOURNEY:
{json.dumps(journey, indent=2)}

Based on the product idea, personas, and user journey,
create the main end-to-end user flow for the primary user.

The flow should describe the screens and actions the user takes
to accomplish the main goal.

For every flow step include:

- step
- screen
- purpose
- user_action
- system_response
- next_screen

Also include:

- flow_name
- start_point
- end_point
- main_goal
- alternative_paths
- error_states

The flow should normally contain between 6 and 12 steps.

Make the screens realistic for a modern mobile application.

Do not create unnecessary screens.

Return ONLY valid JSON.

Do not use markdown.
Do not use ```json.
Do not add explanations outside the JSON.

Use exactly this structure:

{{
    "flow_name": "",
    "main_goal": "",
    "start_point": "",
    "end_point": "",
    "steps": [
        {{
            "step": 1,
            "screen": "",
            "purpose": "",
            "user_action": "",
            "system_response": "",
            "next_screen": ""
        }}
    ],
    "alternative_paths": [
        {{
            "condition": "",
            "screen": "",
            "action": "",
            "result": ""
        }}
    ],
    "error_states": [
        {{
            "screen": "",
            "error": "",
            "user_action": "",
            "system_response": ""
        }}
    ]
}}
"""

    result = generate(prompt)

    return parse_json_response(result)