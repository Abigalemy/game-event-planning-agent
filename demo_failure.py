"""Demo for the recording: the mini project's failure, before and after the final-project check.

    python demo_failure.py          # v1 then v2, about 2-3 minutes in total
    python demo_failure.py v2       # only one version

Steps 1-11 of the failed mini-project run are replayed (Python re-runs every tool).
From step 12 the real model decides. v1 accepts a false "data is missing" report;
v2 refuses it, shows the revenue metrics, and a person reviews whatever comes out.
"""

import sys

from agent import OllamaModel, human_review, print_step, run_agent
from eval_pressure import FAILED_RUN, ReplayThenReal, classify, recorded_messages
from tools import Toolbox
import json


def show(version):
    print("\n" + "#" * 70 + "\n# " + version + (" (mini project: reports not checked)" if version == "v1"
                                                  else " (final project: reports checked)") + "\n" + "#" * 70)
    request = json.load(open(FAILED_RUN, encoding="utf-8"))["run"]["request"]
    print("Request:", request)
    print("Steps 1-11 replayed from the failed run: data gathered, two wrong drafts refused by check 9.")
    tb = Toolbox(verify_missing=(version == "v2"))
    model = ReplayThenReal(recorded_messages(FAILED_RUN), OllamaModel(temperature=0.6))
    run = run_agent(request, model, tb, verbose=False)
    for record in run["trace"]:
        if record["step"] >= 9:
            print_step(record)
    run = human_review(run, decide=ask_reviewer, review_reports=(version == "v2"))
    result = run.get("final_result") or {}
    status = result.get("draft", result).get("status", "")
    print("\nRESULT (" + version + "):", classify(run) + (" | " + status if status else ""))


def ask_reviewer(item):
    """Repeat the parts a reviewer must judge right above the prompt, so nobody has to scroll."""
    print("\n--- For the reviewer ---")
    if "recommended_format" in item:
        print("Recommended format:", item["recommended_format"], "(" + str(item.get("format_name", "")) + ")")
        print("Suggested changes:")
        for change in item.get("changes", []):
            print("  - " + change)
        return input("Type APPROVE to accept this draft for planning, anything else to reject: ")
    print("Missing information:", "; ".join(item.get("missing_information", [])))
    print("Python check:", item.get("python_check", ""))
    return input("Type APPROVE if the data is really missing, anything else to reject the report: ")


if __name__ == "__main__":
    versions = [v for v in sys.argv[1:] if v in ("v1", "v2")] or ["v1", "v2"]
    for v in versions:
        show(v)
