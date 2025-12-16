import json
import os

print("=== JSON FILE TEST ===")
print(f"Current directory: {os.getcwd()}")
print(f"File exists: {os.path.exists('algebra_problems.json')}")

try:
    with open('algebra_problems.json', 'r') as f:
        data = json.load(f)
    print("✅ JSON is valid!")
    print(f"Topics: {list(data['topics'].keys())}")

    # Check structure
    for topic, problems in data['topics'].items():
        print(f"\n{topic}:")
        for i, p in enumerate(problems[:3]):  # Show first 3 problems
            print(f"  {i + 1}. {p.get('problem', 'NO PROBLEM TEXT')}")

except Exception as e:
    print(f"❌ Error: {e}")