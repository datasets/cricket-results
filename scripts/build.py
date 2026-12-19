"""Build data/cricket-matches.csv from the Cricsheet JSON zips in archive/raw/ (men's Tests, ODIs and T20Is).
    python3 scripts/build.py        (standard library only)

One row per match: format, dates, teams, venue, event, toss, result and margin, player of the match.
Read from each match file's "info" block (Cricsheet JSON format 1.x). The build stops if a match id
repeats, a file has no info block, or an outcome type is not recognised.
"""
import csv, json, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
ZIPS = {"Test": "tests_male_json.zip", "ODI": "odis_male_json.zip", "T20I": "t20s_male_json.zip"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


rows, seen = [], set()
for fmt, name in ZIPS.items():
    with zipfile.ZipFile(ROOT / "archive" / "raw" / name) as z:
        for n in z.namelist():
            if not n.endswith(".json"):
                continue
            mid = n[:-5]
            if mid in seen:
                fail(f"repeated match {mid}")
            seen.add(mid)
            info = json.loads(z.read(n)).get("info")
            if not info:
                fail(f"{n}: no info")
            if info.get("gender") != "male" or info.get("team_type") != "international":
                fail(f"{n}: not a men's international match")
            o = info.get("outcome", {})
            by = o.get("by", {})
            if "winner" in o:
                result = "win"
            elif o.get("result") in ("draw", "tie", "no result"):
                result = o["result"]
            elif "eliminator" in o or "bowl_out" in o:
                result = "tie"
            else:
                fail(f"{n}: outcome {o}")
            dates = sorted(info.get("dates", []))
            teams = info.get("teams", ["", ""])
            toss = info.get("toss", {})
            rows.append({"match_id": mid, "format": fmt, "start_date": dates[0], "end_date": dates[-1], "season": info.get("season", ""),
                         "team_1": teams[0], "team_2": teams[1], "venue": info.get("venue", ""), "city": info.get("city", ""),
                         "event": info.get("event", {}).get("name", ""), "toss_winner": toss.get("winner", ""), "toss_decision": toss.get("decision", ""),
                         "result": result, "winner": o.get("winner", o.get("eliminator", o.get("bowl_out", ""))), "margin_runs": by.get("runs", ""),
                         "margin_wickets": by.get("wickets", ""), "by_innings": "true" if by.get("innings") else "",
                         "method": o.get("method", ""), "player_of_match": "; ".join(info.get("player_of_match", []))})
rows.sort(key=lambda r: (r["start_date"], r["format"], r["match_id"]))
with open(ROOT / "data" / "cricket-matches.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(f"data/cricket-matches.csv: {len(rows)} matches")
