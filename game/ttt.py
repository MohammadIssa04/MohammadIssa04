"""Tic-tac-toe in the profile README. Visitors play X by opening an issue titled
`ttt|move|N` (N = 0-8) or `ttt|new`. The title is the ONLY input and is
validated against a strict pattern before anything else happens."""
import json, os, re, random, sys

REPO = os.environ.get("GITHUB_REPOSITORY", "MohammadIssa04/MohammadIssa04")
STATE = os.path.join(os.path.dirname(__file__), "state.json")
README = os.path.join(os.path.dirname(__file__), "..", "README.md")
START, END = "<!--TTT-START-->", "<!--TTT-END-->"
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]


def winner(b):
    for a, c, d in LINES:
        if b[a] and b[a] == b[c] == b[d]:
            return b[a]
    return "draw" if all(b) else None


def ai_move(b):
    free = [i for i, v in enumerate(b) if not v]
    for who in ("O", "X"):  # win first, then block
        for i in free:
            t = b[:]; t[i] = who
            if winner(t) == who:
                return i
    for i in (4, 0, 2, 6, 8, 1, 3, 5, 7):
        if i in free and (i == 4 or random.random() < 0.8):
            return i
    return random.choice(free)


def load():
    try:
        with open(STATE) as f:
            s = json.load(f)
        if len(s["board"]) == 9:
            return s
    except Exception:
        pass
    return {"board": [""] * 9, "wins": 0, "losses": 0, "draws": 0, "result": None}


def link(title):
    t = title.replace("|", "%7C")
    return f"https://github.com/{REPO}/issues/new?title={t}&body=Just+press+%22Submit+new+issue%22.+The+bot+plays+back+in+a+few+seconds."


def render(s):
    b, over = s["board"], s["result"] is not None
    sym = {"X": "❌", "O": "⭕", "": ""}
    rows = []
    for r in range(3):
        cells = []
        for c in range(3):
            i = r * 3 + c
            if b[i]:
                cells.append(sym[b[i]])
            elif over:
                cells.append("·")
            else:
                cells.append(f"[⬜]({link(f'ttt|move|{i}')})")
        rows.append("| " + " | ".join(cells) + " |")
    msg = {"X": "**You won!** 🎉 Start a new game below.", "O": "**I won this one.** 😎 Rematch?",
           "draw": "**Draw.** Another round?", None: "Your move. Click a square (you are ❌)."}[s["result"]]
    out = [msg, "", "| | | |", "|:-:|:-:|:-:|", *rows, "",
           f"[🔄 New game]({link('ttt|new')}) · Score: you {s['wins']} · me {s['losses']} · draws {s['draws']}"]
    return "\n".join(out)


def write_readme(s):
    with open(README, encoding="utf-8") as f:
        txt = f.read()
    a, z = txt.index(START) + len(START), txt.index(END)
    with open(README, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt[:a] + "\n" + render(s) + "\n" + txt[z:])


def main(title):
    m = re.fullmatch(r"ttt\|(new|move\|[0-8])", title.strip())
    if not m:
        print("ignored"); return 1
    s = load()
    if m.group(1) == "new":
        s["board"], s["result"] = [""] * 9, None
        reply = "New game started."
    else:
        i = int(m.group(1).split("|")[1])
        if s["result"] or s["board"][i]:
            print("illegal"); write_readme(s)
            return 2
        s["board"][i] = "X"
        s["result"] = winner(s["board"])
        if not s["result"]:
            s["board"][ai_move(s["board"])] = "O"
            s["result"] = winner(s["board"])
        if s["result"] == "X": s["wins"] += 1
        elif s["result"] == "O": s["losses"] += 1
        elif s["result"] == "draw": s["draws"] += 1
        reply = "Move played."
    with open(STATE, "w") as f:
        json.dump(s, f)
    write_readme(s)
    print(reply)
    return 0


if __name__ == "__main__":
    sys.exit(main(os.environ.get("ISSUE_TITLE", "")))
