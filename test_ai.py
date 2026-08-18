from modules.ai_engine import generate


prompt = """
You are a UX researcher.

Generate one persona for a university parking application.

Include:
- Name
- Age
- Role
- Goals
- Pain points
- Motivation

Keep the answer short.
"""


result = generate(prompt)

print(result)