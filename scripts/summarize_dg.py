import json, glob, os, sys

base = sys.argv[1]  # e.g. exps/aider_3b_fp16
TOOLS = {"view", "bash", "edit", "eval"}

problems = {}
for u in sorted(glob.glob(os.path.join(base, "*"))):
    for t in glob.glob(os.path.join(u, "*", "trajectory.json")):
        problems[os.path.basename(os.path.dirname(t))] = t

resolved, tool_calls, total_steps = [], 0, 0
per = {}
for p, t in sorted(problems.items()):
    d = json.load(open(t))
    status, score, mscore = None, None, None
    sf = os.path.join(os.path.dirname(t), p + "_status.json")
    if os.path.exists(sf):
        st = json.load(open(sf))
        status, score, mscore = st.get("status"), st.get("score"), st.get("max_score")
    if status == "resolved":
        resolved.append(p)
    tc = steps = 0
    for e in d["log"][1:]:
        steps += 1
        act = e.get("action")
        if isinstance(act, dict) and act.get("name") in TOOLS:
            tc += 1
    tool_calls += tc; total_steps += steps
    per[p] = (status, score, mscore, tc, steps)

n = len(problems)
print("=== summary for %s ===" % base)
print("problems with trajectory: %d" % n)
print("solve rate: %d/%d = %.1f%%" % (len(resolved), n, 100.0*len(resolved)/max(n,1)))
print("resolved: %s" % resolved)
print("tool-call rate: %d/%d = %.1f%%" % (tool_calls, total_steps, 100.0*tool_calls/max(total_steps,1)))
print()
for p in sorted(per):
    st, sc, ms, tc, steps = per[p]
    print("  %-22s %-10s score=%s/%s  tool=%d/%d" % (p, st, sc, ms, tc, steps))
