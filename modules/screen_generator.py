import json

from modules.ai_engine import generate
from modules.json_utils import parse_json_response

def generate_screens(idea, personas, journey, user_flow):

    prompt = f"""
You are an expert UI/UX designer.

We are designing this digital product:

PRODUCT IDEA:
{idea}

USER PERSONAS:
{json.dumps(personas, indent=2)}

USER JOURNEY:
{json.dumps(journey, indent=2)}

USER FLOW:
{json.dumps(user_flow, indent=2)}

Based on the product idea, personas, user journey, and user flow,
design the UI structure for every screen in the main user flow.

The goal is to create a clear screen specification that can later
be converted automatically into HTML/CSS wireframes.

For every screen include:

- screen_id
- screen_name
- purpose
- user_goal
- layout
- components
- primary_action
- secondary_actions
- navigation
- states

For every component include:

- name
- type
- purpose
- content

For navigation include:

- destination
- trigger

For states include:

- name
- description

Use realistic mobile application UI patterns.

Do not invent unnecessary screens.

Make sure every screen from the main user flow is represented.

Also include alternative/error screens from the user flow when
they are necessary for the experience.

Return ONLY valid JSON.

Do not use markdown.
Do not use ```json.
Do not add explanations outside the JSON.

Use exactly this structure:

{{
    "product_name": "",
    "screen_count": 0,
    "screens": [
        {{
            "screen_id": "",
            "screen_name": "",
            "purpose": "",
            "user_goal": "",
            "layout": "",
            "components": [
                {{
                    "name": "",
                    "type": "",
                    "purpose": "",
                    "content": ""
                }}
            ],
            "primary_action": {{
                "label": "",
                "action": ""
            }},
            "secondary_actions": [
                {{
                    "label": "",
                    "action": ""
                }}
            ],
            "navigation": [
                {{
                    "destination": "",
                    "trigger": ""
                }}
            ],
            "states": [
                {{
                    "name": "",
                    "description": ""
                }}
            ]
        }}
    ]
}}
"""

    result = generate(prompt)

    return parse_json_response(result)