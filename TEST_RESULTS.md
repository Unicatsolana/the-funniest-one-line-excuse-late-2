# Test results

Command (grader flags, temp output dir):

```sh
python3 -P -s ~/workspace/makefun-excuse-late-2/main.py /tmp/excuse-late-2-test
```

Output:

```
Sorry, my grandma Rose FaceTimed me from inside her purse for six minutes, and I couldn't hang up on a purse. (109 chars) -> /tmp/excuse-late-2-test/entry.txt
```

Verified `/tmp/excuse-late-2-test/entry.txt`:

- Content: `Sorry, my grandma Rose FaceTimed me from inside her purse for six minutes, and I couldn't hang up on a purse.`
- Character count: 109 (gate: 1–140) — pass
- Lines: 1, trailing newline only — pass
- Bytes: 110 UTF-8 — pass
- Exit code: 0
- Rerun byte-identical (md5 `d2333dd43efb05146a22c47fbee9cae0`) — pass

All 32 candidates in CANDIDATES.md were also length-checked; the
longest (Mrs. Chen, 135 chars) stays under the 140 gate.

`validate()` in main.py rejects empty, multi-line, whitespace-padded,
or over-140-character entries before writing; the write is atomic
(temp file + `os.replace`).
