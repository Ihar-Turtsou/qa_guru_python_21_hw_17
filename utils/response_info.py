import json
from jsonschema import validate

def get_info_response(res):
    print(res.status_code, res.url)
    print(json.dumps(res.json(), indent=4, ensure_ascii=False))

def validate_schema(response, schema_file):
    with open(schema_file) as file:
        validate(response, schema=json.loads(file.read()))