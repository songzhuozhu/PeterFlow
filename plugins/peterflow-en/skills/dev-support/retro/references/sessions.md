# Sampling across sessions

Use the requested projects and date range to select active and archived sessions. State dates and timezone for a relative range. Distinguish where skills are maintained, where people use them and which version is installed.

## Local Codex recordings

Include sessions started earlier and continued in the requested period. From the skill directory, run [the sampler](../scripts/session_usage.py) with selected recording paths. Repeat `--workspace` for additional roots. The start is inclusive and the end exclusive. Compressed files require `zstd`.

```sh
python3 scripts/session_usage.py --workspace "$project" \
  --since "$start" --until "$end" "$active_log" "$archived_log"
```

Use timestamps with a timezone such as `2026-12-01T00:00:00+08:00`. Pass only selected `.jsonl` and `.jsonl.zst` files. The sampler filters by event time, excludes subagents and deduplicates by skill name and session ID. Keep the index local and report aggregate counts.

Host injection and a matching name returned by a `SKILL.md` read are evidence of loading. Truncated output and calls spanning files can be missed. Distinguish requests, loads and actual execution. Verify representative successes and failures against user feedback, commands and outcomes. Mere mentions and suggestions do not establish use. Omit secrets and raw logs. Describe coverage gaps before interpreting low counts.
