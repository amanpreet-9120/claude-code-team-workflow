import json, os, re, sys

data = json.load(sys.stdin)
tool = data.get("tool_name", "")
inp = data.get("tool_input", {})

if tool in ("Edit", "Write"):
    hit = os.path.basename(inp.get("file_path", "")) == ".env"
elif tool == "Bash":
    cmd = inp.get("command", "")
    hit = re.search(r"(^|[\s/\"'=<>|;&])\.env(\s|$|[\"';&|])", cmd) is not None
else:
    hit = False

if hit:
    print("Blocked: .env files are protected by a team hook.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
