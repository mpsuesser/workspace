"""Report live OpenCode discovery and session estimates without printing prompt text."""

import json
import os
import subprocess
import time
from pathlib import Path
from urllib.parse import quote


def get(endpoint):
    try:
        result = subprocess.run(
            ["opencode", "api", "get", "/api/" + endpoint],
            check=False,
            capture_output=True,
            text=True,
            timeout=45,
        )
        if result.returncode == 0:
            return json.loads(result.stdout)["data"]
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        pass
    # Avoid echoing the response or stderr, which can include sensitive data.
    resource = endpoint.split("/")[0].split("?")[0]
    raise RuntimeError(f"OpenCode API unavailable: {resource}")


def marcstack(skills):
    registry = {s["id"]: s for s in skills}
    files = sorted((Path.home() / ".agents/skills").glob("*/SKILL.md"))
    missing, overridden, descriptions = [], [], {}
    for path in files:
        name = path.parent.name
        skill = registry.get(name)
        if not skill:
            missing.append(name)
        elif Path(skill.get("path") or "").resolve() != path.resolve():
            overridden.append(name)
        elif skill.get("autoinvoke", True) and skill.get("description"):
            descriptions[name] = len(skill["description"])

    matched = len(files) - len(missing) - len(overridden)
    print(
        f"Marcstack: {matched}/{len(files)} matched, {len(descriptions)} advertised, "
        f"{matched - len(descriptions)} unadvertised"
    )
    for label, names in (("Missing", missing), ("Overridden", overridden)):
        if names:
            print(f"  {label} ({len(names)}):", ", ".join(names[:5]))
    print(f"Advertised descriptions: {sum(descriptions.values()):,} characters")
    for name, size in sorted(descriptions.items(), key=lambda item: -item[1]):
        if size >= 200:
            print(f"  {name}: {size}")


def discovery():
    location = "?location[directory]=" + quote(str(Path.cwd()))
    print(f"Current registry: {Path.cwd()}")
    # A newly opened location can return an empty registry during startup.
    for delay in (0, 0.5, 1, 2):
        time.sleep(delay)
        skills = get("skill" + location)
        if skills:
            break
    else:
        raise RuntimeError("OpenCode skill registry is still empty after startup")

    for server in get("mcp" + location):
        print(f"MCP {server['name']}: {server['status']['status']}")
    refs = get("reference" + location)
    advertised = sum(bool(ref.get("description")) for ref in refs)
    print(f"References: {len(refs)} registered, {advertised} advertised")
    for ref in refs:
        if not Path(ref["path"]).is_dir():
            print(f"  Missing: {ref['name']} ({ref['path']})")
    marcstack(skills)


def session_usage(session):
    endpoint = "session/" + quote(session, safe="")
    rules = get(endpoint).get("permissions") or []
    if any(
        r.get("action") == r.get("resource") == "*" and r.get("effect") == "allow"
        for r in rules
    ):
        print("Session permissions include a blanket allow.")

    usage = get(f"experimental/{endpoint}/context/usage?includeText=false&topItems=1")
    print("Session token estimates (may predate registry changes):")
    for section, minimum in (("system", 0), ("tools", 500)):
        rows = usage["prompt"][section]
        total = sum(row["tokens"] for row in rows)
        detail = f" (showing sources ≥{minimum})" if minimum else ""
        print(f"{section}: {total:,} tokens{detail}")
        for row in sorted(rows, key=lambda item: -item["tokens"]):
            if row["tokens"] >= minimum:
                print(f"  {row['source']}: {row['tokens']:,}")


if __name__ == "__main__":
    try:
        discovery()
        if session := os.environ.get("OPENCODE_SESSION_ID"):
            session_usage(session)
        else:
            print("Run /context-audit in OpenCode for session estimates and Executor.")
    except RuntimeError as error:
        raise SystemExit(str(error)) from None
    except (KeyError, TypeError, AttributeError):
        raise SystemExit("Unexpected OpenCode API response format.") from None
