import json

from modules.ai_engine import generate
from modules.json_utils import parse_json_response

def generate_design_system(
    idea,
    personas,
    screens
):
    """
    Generate a UI design system for the product.

    Inputs:
        idea     -> product idea string
        personas -> generated persona JSON
        screens  -> generated screen JSON

    Returns:
        Python dictionary containing the design system.
    """

    prompt = f"""
You are a senior UI/UX designer and design system specialist.

Your task is to create a complete but simple UI design system
for the following digital product.

PRODUCT IDEA:
{idea}

USER PERSONAS:
{json.dumps(personas, indent=2)}

PRODUCT SCREENS:
{json.dumps(screens, indent=2)}

The design system must be appropriate for the target users,
the product domain, and the generated screens.

Create a consistent visual language that can be used across
all screens of the product.

The design system must include:

1. Product visual style
2. Color palette
3. Typography
4. Spacing system
5. Border radius
6. Buttons
7. Input fields
8. Cards
9. Navigation
10. Icons
11. Accessibility guidelines

IMPORTANT:

- Keep the design system suitable for an MVP.
- Make the design modern and consistent.
- Colors must include valid HEX values.
- Do not use gradients.
- Do not invent unnecessary components.
- Keep the number of colors reasonable.
- Make sure the design system works across all generated screens.

Return ONLY valid JSON.

Do NOT return:
- Markdown
- ```json
- explanations
- comments
- text before the JSON
- text after the JSON

Use exactly this JSON structure:

{{
    "product_style": {{
        "name": "",
        "description": "",
        "design_keywords": []
    }},

    "colors": {{
        "primary": "",
        "secondary": "",
        "background": "",
        "surface": "",
        "text": "",
        "text_secondary": "",
        "border": "",
        "success": "",
        "warning": "",
        "error": ""
    }},

    "typography": {{
        "font_family": "",
        "heading_font_size": "",
        "heading_weight": "",
        "body_font_size": "",
        "body_weight": "",
        "caption_font_size": "",
        "caption_weight": ""
    }},

    "spacing": {{
        "xs": "",
        "sm": "",
        "md": "",
        "lg": "",
        "xl": ""
    }},

    "border_radius": {{
        "small": "",
        "medium": "",
        "large": ""
    }},

    "components": {{
        "button": {{
            "style": "",
            "height": "",
            "radius": ""
        }},

        "input": {{
            "style": "",
            "height": "",
            "radius": ""
        }},

        "card": {{
            "style": "",
            "radius": "",
            "shadow": ""
        }},

        "navigation": {{
            "style": "",
            "position": ""
        }}
    }},

    "icons": {{
        "style": "",
        "size": "",
        "usage": ""
    }},

    "accessibility": {{
        "contrast": "",
        "touch_target": "",
        "font_readability": "",
        "keyboard_navigation": ""
    }}
}}
"""
# ---------------------------------------------
# CALL AI
# ---------------------------------------------

    result = generate(prompt)

# ---------------------------------------------
# PARSE AI RESPONSE
# ---------------------------------------------

    design_system = parse_json_response(result)

# ---------------------------------------------
# VALIDATE STRUCTURE
# ---------------------------------------------

    required_sections = [
        "product_style",
        "colors",
        "typography",
        "spacing",
        "border_radius",
        "components",
        "icons",
        "accessibility"
    ]

    for section in required_sections:

        if section not in design_system:

            raise ValueError(
                f"Design system is missing "
                f"required section: {section}"
            )

# ---------------------------------------------
# VALIDATE COLORS
# ---------------------------------------------

    required_colors = [
        "primary",
        "secondary",
        "background",
        "surface",
        "text",
        "text_secondary",
        "border",
        "success",
        "warning",
        "error"
    ]

    for color in required_colors:

        if color not in design_system["colors"]:

            raise ValueError(
                f"Missing color: {color}"
            )

    # ---------------------------------------------
    # RETURN
    # ---------------------------------------------

    return design_system