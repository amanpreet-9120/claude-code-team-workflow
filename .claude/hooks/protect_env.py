import json, os, sys

data = json.load(sys.stdin)
path = data.get("tool_input", {}).get("file_path", "")
if os.path.basename(path) == ".env":
    print("Blocked: .env files are protected by a team hook.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
