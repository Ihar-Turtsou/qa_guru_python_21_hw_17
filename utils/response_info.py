
import json

def get_info_response(res):
    print(res.status_code, res.url)
    print(json.dumps(res.json(), indent=4, ensure_ascii=False))
