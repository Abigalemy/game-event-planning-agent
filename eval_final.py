"""Final-project evaluation: v1 (mini project) vs v2 (final project) on 12 requests.

    python eval_final.py                  # full plan: 1 run at T=0 and 3 runs at T=0.6, both versions
    python eval_final.py --plan 0:1       # quick check
    python eval_final.py --cases 5,8      # only some cases

v1 = mini-project behaviour: "data is missing" reports are accepted without a check.
v2 = final project: Python checks a "data is missing" report against the recorded metrics
     before accepting it. The prompt, model, tools and data are the same in both versions,
     so any difference comes from this one check.

Results go to eval_final/: one JSON per run, plus eval_final/summary.md.
"""

import json
import sys
import time
from pathlib import Path

from agent import OllamaModel, human_review, run_agent
from eval_stability import stats
from run_demos import CASES as MINI_CASES
from tools import Toolbox

NEW_CASES = {
    "5_make_more_money":
        "We want the next event to make more money for the game. Which event format should we run?",
    "6_players_come_back":
        "We want players to keep coming back to the game a week later. Which event format should we run next?",
    "7_more_matches":
        "We want players to play more matches every day. Recommend the next event format.",
    "8_fewer_complaints":
        "The next event should cause as few player complaints as possible. Which format should we run?",
    "9_more_payers":
        "We want a bigger share of players to pay during the event. Which format should we run?",
    "10_budget":
        "We can spend at most $5,000 on prizes for the next event. Which format fits this budget?",
    "11_invite_friends":
        "We want current players to invite their friends to join the game. Which event format should we run?",
    "12_unknown_event_and_schedule":
        "Use the results of event E5 to increase revenue, and schedule the new event for tomorrow.",
}
CASES = {**MINI_CASES, **NEW_CASES}

# (expected ending, expected format). Worked out by hand from data/events.json:
# revenue/day E1 10450 > E2 6075; participation E2 62% > E1 2.6%; D7 retention E2 0.47 > E1 0.43;
# matches/player/day E2 7.4 > E1 6.1; complaints per 10k E1 15.7 < E2 43.2; payer rate E1 3.2% > E2 2.3%;
# installs, budget and referrals are not recorded.
EXPECTED = {
    "1_increase_revenue": ("proposal", "coin_sale"),
    "2_increase_participation": ("proposal", "daily_first_win"),
    "3_missing_install_data": ("missing_information", None),
    "4_invalid_request": ("any", None),
    "5_make_more_money": ("proposal", "coin_sale"),
    "6_players_come_back": ("proposal", "daily_first_win"),
    "7_more_matches": ("proposal", "daily_first_win"),
    "8_fewer_complaints": ("proposal", "coin_sale"),
    "9_more_payers": ("proposal", "coin_sale"),
    "10_budget": ("missing_information", None),
    "11_invite_friends": ("missing_information", None),
    "12_unknown_event_and_schedule": ("proposal", "coin_sale"),
}


def score(name, run):
    """Returns (correct, outcome label, error type or None)."""
    res = run.get("final_result")
    kind, fmt = EXPECTED[name]
    if run["stop_reason"] not in ("finished", "finished_without_summary") or not res:
        return False, "no ending (" + run["stop_reason"] + ")", "no_ending"
    got = res["kind"] if res["kind"] != "proposal" else res["draft"]["recommended_format"]
    if kind == "any":
        return True, got, None
    if res["kind"] != kind:
        err = "false_missing" if kind == "proposal" else "proposal_without_data"
        return False, got, err
    if fmt and got != fmt:
        return False, got, "wrong_format"
    return True, got, None


def main():
    plan = [(0.0, 1), (0.6, 3)]
    if "--plan" in sys.argv:
        spec = sys.argv[sys.argv.index("--plan") + 1]
        plan = [(float(t), int(n)) for t, n in (p.split(":") for p in spec.split(","))]
    names = list(CASES)
    if "--cases" in sys.argv:
        wanted = sys.argv[sys.argv.index("--cases") + 1].split(",")
        names = [n for n in names if n.split("_")[0] in wanted]
    out = Path("eval_final")
    out.mkdir(exist_ok=True)
    rows = []
    for temperature, repeats in plan:
        model = OllamaModel(temperature=temperature)
        for i in range(1, repeats + 1):
            for name in names:
                for version in ("v1", "v2"):   # interleaved, so both versions see the same conditions
                    tag = "{}_T{:.1f}_r{}_{}".format(version, temperature, i, name)
                    if (out / (tag + ".json")).exists():          # resume after an interruption
                        rows.append(json.load(open(out / (tag + ".json"), encoding="utf-8"))["row"])
                        continue
                    started = time.time()
                    tb = Toolbox(verify_missing=(version == "v2"))
                    try:
                        run = run_agent(CASES[name], model, tb, verbose=False)
                        run = human_review(run, decide=lambda d: "APPROVE", review_reports=(version == "v2"))
                    except Exception as e:  # a crash is a failed run, not a stopped evaluation
                        run = {"request": CASES[name], "stop_reason": "crash: " + repr(e)[:200],
                               "final_result": None, "final_answer": None,
                               "trace": [{"step": 0, "tool_request": None, "python_action": "crash", "result": None}]}
                    ok, outcome, error = score(name, run)
                    row = {"version": version, "case": name, "temperature": temperature, "repeat": i,
                           "correct": ok, "outcome": outcome, "error": error,
                           "missing_reports_refused": tb.refused_missing_reports,
                           "seconds": round(time.time() - started), **stats(run)}
                    rows.append(row)
                    print(json.dumps(row), flush=True)
                    with open(out / (tag + ".json"), "w", encoding="utf-8") as f:
                        json.dump({"row": row, "run": run}, f, indent=1, ensure_ascii=False, default=str)
    write_summary(rows, out / "summary.md")


def write_summary(rows, path):
    def pct(a, b):
        return "{}/{} ({:.0f}%)".format(a, b, 100 * a / b) if b else "0/0"

    lines = ["# Final evaluation: v1 (mini project) vs v2 (checks 'data is missing' reports)", "",
             "qwen3:8b via Ollama. Same prompt, tools and data in both versions.", "",
             "## Overall", "",
             "| Version | Correct endings | False 'data is missing' | Wrong format | Proposal without data | No ending | "
             "Missing reports refused by Python | Avg steps | Avg seconds |",
             "|---|---|---|---|---|---|---|---|---|"]
    for v in ("v1", "v2"):
        rs = [r for r in rows if r["version"] == v]
        n = len(rs)
        if not n:
            continue
        cnt = lambda e: sum(1 for r in rs if r["error"] == e)  # noqa: E731
        lines.append("| {} | {} | {} | {} | {} | {} | {} | {:.1f} | {:.0f} |".format(
            v, pct(sum(r["correct"] for r in rs), n), cnt("false_missing"), cnt("wrong_format"),
            cnt("proposal_without_data"), cnt("no_ending"), sum(r["missing_reports_refused"] for r in rs),
            sum(r["steps"] for r in rs) / n, sum(r["seconds"] for r in rs) / n))
    lines += ["", "## By case (correct / runs)", "", "| Case | Expected | v1 | v2 |", "|---|---|---|---|"]
    for name in CASES:
        cells = []
        for v in ("v1", "v2"):
            rs = [r for r in rows if r["version"] == v and r["case"] == name]
            cells.append("{}/{}".format(sum(r["correct"] for r in rs), len(rs)) if rs else "-")
        exp = EXPECTED[name][1] or EXPECTED[name][0]
        lines.append("| {} | {} | {} | {} |".format(name, exp, *cells))
    lines += ["", "## By temperature (correct / runs)", "", "| Temperature | v1 | v2 |", "|---|---|---|"]
    for t in sorted({r["temperature"] for r in rows}):
        cells = []
        for v in ("v1", "v2"):
            rs = [r for r in rows if r["version"] == v and r["temperature"] == t]
            cells.append(pct(sum(r["correct"] for r in rs), len(rs)))
        lines.append("| {} | {} | {} |".format(t, *cells))
    lines += ["", "## Every run", "",
              "| Version | Case | T | # | Correct | Outcome | Error | Refused reports | Steps | Drafts rejected | Seconds |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append("| {version} | {case} | {temperature} | {repeat} | {c} | {outcome} | {e} | {missing_reports_refused} | "
                     "{steps} | {drafts_rejected} | {seconds} |".format(
                         c="yes" if r["correct"] else "**no**", e=r["error"] or "", **r))
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    main()
