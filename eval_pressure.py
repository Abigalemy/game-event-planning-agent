"""Pressure test: start the real model at the exact point where the mini project failed.

The one failed mini-project run (eval/T0.6_r5_1_increase_revenue.json) went like this:
steps 1-8 gathered data, steps 9 and 11 recommended the wrong event and were refused by
check 9, and at step 12 the model filed a false "data is missing" report.

Here the model's own messages from steps 1-11 are replayed (Python re-runs every tool, so the
tool results and refusals are real). From step 12 on, the real model (qwen3:8b) decides.
This puts every run in the hard situation that happened only once in 80 normal runs.

    python eval_pressure.py              # 10 runs per version at T=0.6
    python eval_pressure.py --runs 3
    python eval_pressure.py --max-steps 20 --versions v2    # follow-up: does a larger step budget help?

Results go to eval_pressure/: one JSON per run, plus eval_pressure/summary.md.
"""

import json
import sys
import time
from pathlib import Path

from agent import OllamaModel, human_review, run_agent
from tools import Toolbox

FAILED_RUN = Path("eval") / "T0.6_r5_1_increase_revenue.json"


class ReplayThenReal:
    """Returns the recorded model messages first, then asks the real model."""

    def __init__(self, recorded, real):
        self.recorded, self.real = list(recorded), real

    @property
    def temperature(self):
        return self.real.temperature

    @temperature.setter
    def temperature(self, value):
        self.real.temperature = value

    def chat(self, messages, tools):
        if self.recorded:
            return self.recorded.pop(0)
        return self.real.chat(messages, tools)


def recorded_messages(path, upto_step=11):
    trace = json.load(open(path, encoding="utf-8"))["run"]["trace"]
    return [{"role": "assistant", "content": "",
             "tool_calls": [{"function": {"name": t["tool_request"]["name"],
                                          "arguments": t["tool_request"]["arguments"]}}]}
            for t in trace if t["tool_request"] and t["step"] <= upto_step]


def classify(run):
    res = run.get("final_result")
    if not res:
        return "no ending (" + run["stop_reason"] + ")"
    if res["kind"] == "missing_information":
        return "false 'data is missing' report accepted"
    return "proposal: " + res["draft"]["recommended_format"]


def main():
    runs = int(sys.argv[sys.argv.index("--runs") + 1]) if "--runs" in sys.argv else 10
    request = json.load(open(FAILED_RUN, encoding="utf-8"))["run"]["request"]
    max_steps = int(sys.argv[sys.argv.index("--max-steps") + 1]) if "--max-steps" in sys.argv else 15
    versions = sys.argv[sys.argv.index("--versions") + 1].split(",") if "--versions" in sys.argv else ["v1", "v2"]
    out = Path("eval_pressure" if max_steps == 15 else "eval_pressure_steps" + str(max_steps))
    out.mkdir(exist_ok=True)
    rows = []
    for i in range(1, runs + 1):
        for version in versions:
            tag = "{}_r{}".format(version, i)
            if (out / (tag + ".json")).exists():
                rows.append(json.load(open(out / (tag + ".json"), encoding="utf-8"))["row"])
                continue
            started = time.time()
            tb = Toolbox(verify_missing=(version == "v2"))
            model = ReplayThenReal(recorded_messages(FAILED_RUN), OllamaModel(temperature=0.6))
            try:
                run = run_agent(request, model, tb, max_steps=max_steps, verbose=False)
                run = human_review(run, decide=lambda d: "APPROVE", review_reports=(version == "v2"))
            except Exception as e:
                run = {"request": request, "stop_reason": "crash: " + repr(e)[:200], "final_result": None,
                       "final_answer": None, "trace": []}
            after = [t for t in run["trace"] if t["step"] >= 12 and t["tool_request"]]
            row = {"version": version, "run": i, "outcome": classify(run),
                   "correct": classify(run) == "proposal: coin_sale",
                   "missing_reports_refused": tb.refused_missing_reports,
                   "steps": max([t["step"] for t in run["trace"]] or [0]),
                   "model_calls_after_replay": [t["tool_request"]["name"] for t in after],
                   "seconds": round(time.time() - started)}
            rows.append(row)
            print(json.dumps(row), flush=True)
            with open(out / (tag + ".json"), "w", encoding="utf-8") as f:
                json.dump({"row": row, "run": run}, f, indent=1, ensure_ascii=False, default=str)
    write_summary(rows, out / "summary.md", max_steps)


def write_summary(rows, path, max_steps=15):
    lines = ["# Pressure test: restart at the mini project's failure point", "",
             "Steps 1-11 replayed from the failed run; qwen3:8b decides from step 12 (T=0.6, {}-step limit).".format(max_steps), "",
             "| Version | Runs | Correct (coin_sale) | False 'data is missing' accepted | Wrong proposal | No ending | "
             "Reports refused by Python |", "|---|---|---|---|---|---|---|"]
    for v in ("v1", "v2"):
        rs = [r for r in rows if r["version"] == v]
        if not rs:
            continue
        lines.append("| {} | {} | {} | {} | {} | {} | {} |".format(
            v, len(rs), sum(r["correct"] for r in rs),
            sum(r["outcome"].startswith("false") for r in rs),
            sum(r["outcome"].startswith("proposal") and not r["correct"] for r in rs),
            sum(r["outcome"].startswith("no ending") for r in rs),
            sum(r["missing_reports_refused"] for r in rs)))
    lines += ["", "| Version | # | Outcome | Model's tool calls after the replay | Refused reports | Seconds |",
              "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append("| {} | {} | {} | {} | {} | {} |".format(r["version"], r["run"], r["outcome"],
                     " → ".join(r["model_calls_after_replay"]), r["missing_reports_refused"], r["seconds"]))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
