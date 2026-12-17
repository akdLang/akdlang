"""Observe the original Python runners without changing their assertions."""
import json
from pathlib import Path
import runpy
import sys

script, folder, *arguments = sys.argv[1:]
sys.argv = [script, *arguments]


def log_case(frame, event, result):
    if event != "return":
        return
    code = frame.f_code
    if code.co_name == "run" and code.co_filename == script:
        local = frame.f_locals
        process = local.get("p")
        record = dict(case=local["c"], phase=local["phase"], passed=local["ok"])
    elif (code.co_name == "run" and frame.f_back and
          frame.f_back.f_code.co_filename == script and script.endswith("test-memory.py")
          and result is not None and len(result.args) == 1):
        local = frame.f_back.f_locals
        process = result
        record = {k: local[k] for k in ("name", "mode", "source", "out", "kw")}
    else:
        return
    if process is not None:
        record.update(code=process.returncode, stdout=process.stdout, stderr=process.stderr)
    print(json.dumps(record, default=lambda b: {"hex": b.hex()}, ensure_ascii=False),
          file=stream, flush=True)


with (Path(folder) / (Path(script).stem + ".jsonl")).open("x") as stream:
    sys.setprofile(log_case)
    try:
        runpy.run_path(script, run_name="__main__")
    finally:
        sys.setprofile(None)
