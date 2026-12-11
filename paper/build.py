"""Build both-edition figures and typeset the canonical Markdown manuscript."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import re
import shutil
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import typst

PAPER = Path(__file__).resolve().parent
ROOT = PAPER.parent
SOURCE = PAPER / "corrigibility-games.md"
OUT = ROOT / "output" / "pdf" / "corrigibility-games.pdf"
EVIDENCE = "https://github.com/TristanMiano/corrigibility-games/blob/6da67a10bea166bc7aa8a5f76fea44a5b8b78c74/"
INK, TEAL, GOLD = "#203548", "#17665e", "#a45025"


def figures():
    directory = PAPER / "figures"
    directory.mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10.5,
                         "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                         "axes.spines.top": False, "axes.spines.right": False})

    def save(fig, name):
        fig.savefig(directory / name, dpi=240, bbox_inches="tight", pad_inches=0.1,
                    facecolor="white")
        plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.55, 3.1), layout="constrained")
    strength = np.linspace(0, 1, 201)
    ax.fill_between(strength, 80 * strength, 20 + 80 * strength,
                    color="#c6e4da", label="Both prefer the split (interior)")
    ax.plot(strength, 20 + 80 * strength, color=GOLD, linestyle="--",
            label="Maximum A can receive with B willing to sign")
    ax.plot(strength, 80 * strength, color=TEAL, label="Minimum A will accept")
    ax.plot([.8, .8], [64, 84], color=INK, linewidth=2)
    ax.scatter([.8, .8], [64, 84], facecolor="white", edgecolor=INK, zorder=3)
    ax.set(xlabel="A’s probability of winning a contest", ylabel="Peaceful award to A",
           xlim=(0, 1), ylim=(0, 100))
    ax.legend(fontsize=8, frameon=False, loc="upper left")
    save(fig, "peaceful-splits.png")

    fig, ax = plt.subplots(figsize=(6.55, 3.15), layout="constrained")
    rho = np.linspace(0, 1, 301)
    ax.plot(rho, rho**2 / 2, color=TEAL, linewidth=2.5, label="Gain before installation")
    ax.axhline(.125, color=GOLD, linestyle="--", label="Installation cost per founder")
    ax.fill_between(rho, .125, rho**2 / 2, where=rho>.5, color="#c6e4da", alpha=.9)
    ax.scatter([.5, 1], [.125, .5], color=INK, zorder=3)
    ax.set(xlabel="Usefulness of the other factory’s research (ρ)",
           ylabel="Own-color output per founder", xlim=(0, 1.025), ylim=(0, .55))
    ax.legend(fontsize=8.5, loc="upper left", frameon=False)
    save(fig, "shared-research.png")

    fig, ax = plt.subplots(figsize=(6.55, 2.72), layout="constrained")
    for y, upper in [(1, 4.3316), (0, 4.3016)]:
        ax.plot([4.208, upper], [y, y], color=TEAL, linewidth=6, solid_capstyle="butt")
        ax.scatter([4.208, upper], [y, y], color=TEAL, s=30)
        ax.text(4.207, y+.16, "4.208", fontsize=9, color=TEAL, ha="center")
        ax.text(upper, y+.16, f"{upper:.4f}", fontsize=9, color=TEAL, ha="center")
    training_values = [(4.25, "Before training", INK, "o"), (4.32, "After training", GOLD, "D")]
    for val, label, color, marker in training_values:
        ax.axvline(val, color=color, linestyle=":", linewidth=1)
        ax.scatter([val, val], [0, 1], color=color, marker=marker, s=42, label=label, zorder=4)
    ax.set(yticks=[0, 1], yticklabels=["Cheaper peer offer", "Original peer offer"],
           xlabel="Human value from operating independently", xlim=(4.19, 4.355), ylim=(-.32, 1.65))
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.01), ncol=2, fontsize=8.5, frameon=False)
    save(fig, "human-operating-right.png")


def pandoc_executable():
    if command := shutil.which("pandoc"):
        return command
    import pypandoc
    return pypandoc.get_pandoc_path()


def to_typst(markdown, pandoc):
    result = subprocess.run(
        [pandoc, "--from=markdown+tex_math_dollars-simple_tables-multiline_tables",
         "--to=typst", "--wrap=none", "--lua-filter", str(PAPER / "print.lua")],
        input=markdown, capture_output=True, text=True, encoding="utf-8", check=True,
    )
    if result.stderr:
        raise RuntimeError(result.stderr)
    return result.stdout


def main():
    figures()
    manuscript = SOURCE.read_text(encoding="utf-8")
    front, remainder = manuscript.split("\n## Contents\n", 1)
    intro = re.search(r"^## 1\. ", remainder, re.MULTILINE)
    if not intro:
        raise ValueError("Missing first chapter after contents")
    body = remainder[intro.start():]
    for directory in ("research", "tests"):
        body = body.replace(f"](../{directory}/", f"]({EVIDENCE}{directory}/")
    body = body.replace("](figures/", "](/paper/figures/")
    pandoc = pandoc_executable()
    title, subtitle, author, abstract = front.strip().split("\n\n", 3)
    front_typst = (to_typst(title, pandoc)
                   + "\n#text(size: 16pt, fill: accent)[" + to_typst(subtitle, pandoc).strip() + "]\n"
                   + "\n#v(10pt)\n#text(size: 10.5pt)[" + to_typst(author, pandoc).strip() + "]\n"
                   + "\n#v(16pt)\n" + to_typst(abstract, pandoc))
    contents_intro = to_typst(remainder.split("\n1. [", 1)[0].strip(), pandoc)
    chapters, references = body.split("\n## Sources and research record\n", 1)
    body_typst = (to_typst(chapters, pandoc)
                  + "\n#set text(size: 11.5pt)\n#set par(leading: .82em)\n"
                  + to_typst("## Sources and research record\n" + references, pandoc))
    style = (PAPER / "layout.typ").read_text(encoding="utf-8")
    text = (style + "\n" + front_typst
            + "\n#pagebreak()\n#heading(level: 1, outlined: false)[Contents]\n" + contents_intro
            + "\n#v(8pt)\n#outline(depth: 2, title: none, indent: 0pt)\n"
            + body_typst)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".paper-", dir=PAPER) as work:
        source = Path(work) / "edition.typ"
        source.write_text(text, encoding="utf-8")
        output = Path(work) / OUT.name
        typst.compile(str(source), output=str(output), root=str(ROOT), timestamp=1796947200)
        os.replace(output, OUT)
    print(OUT)


if __name__ == "__main__":
    main()
