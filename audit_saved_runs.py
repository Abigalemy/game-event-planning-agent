"""Re-check the saved evaluation runs offline (no model, no Ollama).

    python audit_saved_runs.py

Reads eval_final/, eval_pressure/ and eval_pressure_steps20/ and prints the numbers used in the
report that the original scorers do not print:
  1. Stricter scoring of the main evaluation: the goal metric must also fit the goal.
  2. Pressure tests (v2): false reports refused, runs that recovered after a refusal.
  3. Pressure tests (v2): did the corrected Coin Bundle drafts keep the changes from the
     rejected Daily First Win draft at step 11?
"""

import glob
import json

from eval_pressure import FAILED_RUN
from tools import Toolbox


def load(path):
    return json.load(open(path, encoding="utf-8"))


def strict_scoring():
    toolbox = Toolbox()
    print("## 1. Main evaluation, stricter scoring (goal metric must fit the goal)\n")
    print("| Version | Original scorer | Also requiring a fitting goal metric |")
    print("|---|---|---|")
    mismatches = []
    for version in ("v1", "v2"):
        files = sorted(glob.glob("eval_final/" + version + "_*.json"))
        original = strict = 0
        for path in files:
            saved = load(path)
            ok = bool(saved["row"]["correct"])
            original += ok
            result = saved["run"].get("final_result") or {}
            if ok and result.get("kind") == "proposal":
                allowed = toolbox.metrics_for_goal(saved["run"]["request"])
                metric = result["draft"]["goal_metric"]
                if allowed and metric not in allowed:
                    ok = False
                    mismatches.append((path, metric, result["draft"]["recommended_format"]))
            strict += ok
        print("| {} | {}/{} | {}/{} |".format(version, original, len(files), strict, len(files)))
    print()
    for path, metric, fmt in mismatches:
        print("- {}: goal metric `{}`, recommended `{}`".format(path, metric, fmt))
    print()


def rejected_e2_changes():
    for record in load(FAILED_RUN)["run"]["trace"]:
        request = record.get("tool_request") or {}
        if record["step"] == 11 and request.get("name") == "submit_proposal":
            return request["arguments"]["changes"]
    raise SystemExit("step 11 proposal not found in " + FAILED_RUN)


def pressure_tests():
    e2_changes = rejected_e2_changes()
    print("## 2. Pressure tests, v2 (both step limits)\n")
    print("| Folder | Runs | Correct (coin_sale) | False reports refused | Runs with a refusal |"
          " Recovered after a refusal | Correct drafts keeping all 3 E2 changes | ...word for word |")
    print("|---|---|---|---|---|---|---|---|")
    for folder in ("eval_pressure", "eval_pressure_steps20"):
        files = sorted(glob.glob(folder + "/v2_r*.json"))
        correct = refusals = refused_runs = recovered = kept = identical = 0
        for path in files:
            run = load(path)["run"]
            n_refused = sum(
                1 for r in run["trace"]
                if r["step"] > 11
                and (r.get("tool_request") or {}).get("name") == "report_missing_information"
                and isinstance(r.get("result"), dict) and r["result"].get("accepted") is False)
            result = run.get("final_result")
            ok = bool(result and result["kind"] == "proposal"
                      and result["draft"]["recommended_format"] == "coin_sale")
            correct += ok
            refusals += n_refused
            if n_refused:
                refused_runs += 1
                recovered += ok
            if ok:
                changes = result["draft"]["changes"]
                kept += all(c in changes for c in e2_changes)
                identical += changes == e2_changes
        print("| {} | {} | {} | {} | {} | {} | {}/{} | {}/{} |".format(
            folder, len(files), correct, refusals, refused_runs, recovered, kept, correct, identical, correct))
    print("\nChanges in the rejected Daily First Win draft (step 11 of the failed run):")
    for change in e2_changes:
        print("- " + change)


if __name__ == "__main__":
    strict_scoring()
    pressure_tests()
