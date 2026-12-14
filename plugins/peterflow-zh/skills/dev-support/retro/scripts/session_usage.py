"""Find skill-loading evidence in explicitly selected local Codex rollouts."""
import argparse
from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path
import re
import subprocess


def timestamp(value):
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("Specify a UTC offset")
    return result


def evidence(lines, args):
    first = json.loads(next(lines, b""))
    if first["type"] != "session_meta":
        raise ValueError("Expected Codex session_meta")
    meta = first["payload"]
    if isinstance(meta.get("source"), dict) and "subagent" in meta["source"]:
        return False
    cwd = Path(meta["cwd"])
    if not any(root == cwd or root in cwd.parents for root in args.workspace):
        return False

    calls = {}
    for line in lines:
        event = json.loads(line)
        if event["type"] != "response_item" or not args.since <= timestamp(event["timestamp"]) < args.until:
            continue
        item = event["payload"]
        kind = item["type"]
        if kind == "message" and item.get("role") == "user":
            for part in item["content"]:
                match = re.match(r"\s*<skill>\s*<name>([\w.-]+)</name>", part.get("text", ""))
                if match:
                    yield match[1], meta["id"]
        elif kind in ("function_call", "custom_tool_call"):
            command = item.get("input", item.get("arguments", ""))
            names = set(re.findall(r"[/\\]([\w.-]+)[/\\]SKILL\.md\b", command))
            if names:
                calls[item["call_id"]] = names
        elif kind in ("function_call_output", "custom_tool_call_output"):
            # Some host messages are outputs without a matching tool call.
            names = calls.pop(item.get("call_id"), None)
            if not names:
                continue
            output = item["output"]
            if isinstance(output, list):
                output = "\n".join(part.get("text", "") for part in output)
            returned = re.findall(r"""(?m)^\s*name:\s*["']?([\w.-]+)["']?\s*$""",
                                  output.replace("\\n", "\n").replace('\\"', '"'))
            for name in names.intersection(returned):
                yield name, meta["id"]
    return True


def read_log(path, args):
    if path.name.endswith(".jsonl.zst"):
        with subprocess.Popen(["zstd", "-qqdc", "--", str(path)], stdout=subprocess.PIPE) as process:
            try:
                consumed = yield from evidence(process.stdout, args)
            finally:
                process.stdout.close()
            # A filtered-out session closes the pipe after its metadata.
            if consumed and process.wait() != 0:
                raise ValueError("zstd could not decode the recording")
    elif path.suffix == ".jsonl":
        with path.open("rb") as source:
            yield from evidence(source, args)
    else:
        raise ValueError("Expected .jsonl or .jsonl.zst")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, action="append", required=True)
    parser.add_argument("--since", type=timestamp, required=True, help="Inclusive ISO timestamp with timezone")
    parser.add_argument("--until", type=timestamp, required=True, help="Exclusive ISO timestamp with timezone")
    parser.add_argument("logs", type=Path, nargs="+")
    args = parser.parse_args()
    if args.since >= args.until:
        parser.error("--until must follow --since")
    args.workspace = [root.absolute() for root in args.workspace]
    skills = defaultdict(set)
    for path in args.logs:
        try:
            for name, session in read_log(path, args):
                skills[name].add(session)
        except (OSError, ValueError, KeyError, TypeError) as error:
            parser.error(f"{path.name} ({type(error).__name__}). Check the recording and zstd for .zst files.")
    print(json.dumps({name: sorted(ids) for name, ids in sorted(skills.items())}, indent=2))


if __name__ == "__main__":
    main()
