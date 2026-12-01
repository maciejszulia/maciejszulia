#!/usr/bin/env python3
"""Render the "How I work" diagram of the profile README: English and Polish, light and dark.

Usage: python3 tools/render_how_i_work.py [path to claude-code-skills/tools]

The drawing code is render_diagrams.py from github.com/maciejszulia/claude-code-skills
(horizontal and vertical lines only, one font, no floating nodes; it asserts all three).
This file holds only the diagram text and the two colour themes.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "claude-code-skills", "tools"))
import render_diagrams as rd  # noqa: E402

TEXT = {
    "": {
        "title": ["I write the requirements, AI agents write the code, and I accept the result on tests.",
                  "Each tool in the lower row is a public repository that covers one stage."],
        "req": ["Requirements", "I write them in", "controlled language"],
        "lead": ["Lead session", "plans the work,", "reviews the result"],
        "code": ["Second session", "measures and", "writes the code"],
        "tests": ["Tests", "I accept the result", "only on tests"],
        "prod": ["Production", "booking website,", "reception panel"],
        "pk": ["PK and CE", "one meaning", "per sentence"],
        "skills": ["claude-code-skills", "memory, drift check,", "lead handoff"],
        "tractatus": ["tractatus-skills", "what must be true", "before \"done\""],
        "sandbox": ["pullrequest-sandbox", "untrusted code in", "Docker, no network"],
    },
    ".pl": {
        "title": ["Piszę wymagania, agenci AI piszą kod, a ja odbieram wynik na testach.",
                  "Każde narzędzie w dolnym wierszu to publiczne repozytorium dla 1 etapu."],
        "req": ["Wymagania", "piszę je w języku", "kontrolowanym"],
        "lead": ["Sesja lidera", "planuje pracę,", "ocenia wynik"],
        "code": ["Druga sesja", "mierzy i pisze", "kod"],
        "tests": ["Testy", "odbieram wynik", "tylko na testach"],
        "prod": ["Produkcja", "serwis rezerwacji,", "panel recepcji"],
        "pk": ["PK i CE", "jedno znaczenie", "zdania"],
        "skills": ["claude-code-skills", "pamięć, drift check,", "lead handoff"],
        "tractatus": ["tractatus-skills", "co musi być prawdą", "przed „zrobione”"],
        "sandbox": ["pullrequest-sandbox", "obcy kod w Dockerze", "bez sieci"],
    },
}
STAGES = ["req", "lead", "code", "tests", "prod"]
TOOLS = ["pk", "skills", "tractatus", "sandbox"]  # tool i stands under stage i
# name: (ink, red, grey, background); the dark values follow GitHub's dark theme
THEMES = {"light": (rd.INK, rd.RED, rd.GREY, "#ffffff"), "dark": ("#e6edf3", "#ff7b72", "#21262d", "#0d1117")}


def diagram(t):
    nodes = [rd.node(s, i, 0, t[s], "stage") for i, s in enumerate(STAGES)]
    nodes += [rd.node(s, i, 1, t[s], "skill") for i, s in enumerate(TOOLS)]
    edges = list(zip(STAGES, STAGES[1:])) + list(zip(STAGES, TOOLS))
    return {"title": t["title"], "cols": len(STAGES), "nodes": nodes, "edges": edges}


def main():
    out_dir = os.path.join(HERE, "..", "assets")
    for suffix, t in TEXT.items():
        for theme, (ink, red, grey, background) in THEMES.items():
            rd.INK, rd.RED, rd.GREY = ink, red, grey
            svg = rd.render("how-i-work", diagram(t)).replace("#ffffff", background)
            with open(os.path.join(out_dir, f"how-i-work-{theme}{suffix}.svg"), "w", encoding="utf-8") as f:
                f.write(svg)
    print(f"{len(TEXT) * len(THEMES)} diagrams written to {os.path.normpath(out_dir)}")


if __name__ == "__main__":
    main()
