import json

with open('test_cases.json') as f:
    tests = json.load(f)
    
print(tests['test_suite'][0]['name'])  # Output: "Block HTTP Test"
