from modules.json_utils import parse_json_response

print("Testing JSON parser...")


# Test 1
response = '{"name": "John", "age": 21}'

result = parse_json_response(response)

print("Test 1:", result)


# Test 2
response = (
    "```json\n"
    "{\n"
    '    "name": "Sarah",\n'
    '    "age": 22\n'
    "}\n"
    "```"
)

result = parse_json_response(response)

print("Test 2:", result)


# Test 3
response = (
    "{\n"
    '    "name": "University Student",\n'
    '    "background": "A student who\n'
    'parks on campus every day"\n'
    "}"
)

result = parse_json_response(response)

print("Test 3:", result)


# Validation
assert result["name"] == "University Student"

assert "parks on campus" in result["background"]

print()
print("JSON parser validation: PASSED")