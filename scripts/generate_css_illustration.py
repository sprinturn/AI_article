#!/usr/bin/env python3
"""Generate a reproducible toy CSS sensitivity illustration.

This script writes:
- figures/css_sensitivity_illustration.csv
- figures/css_sensitivity_illustration.tex
- figures/css_sensitivity_illustration.pdf

The model is intentionally stylized. It is not empirical validation.
"""

from __future__ import annotations

import csv
import math
import random
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIGURES_DIR = PROJECT_ROOT / "figures"
CSV_PATH = FIGURES_DIR / "css_sensitivity_illustration.csv"
TEX_PATH = FIGURES_DIR / "css_sensitivity_illustration.tex"
PDF_PATH = FIGURES_DIR / "css_sensitivity_illustration.pdf"
OUTPUT_STEM = PDF_PATH.stem


def mean(values: list[float]) -> float:
    return sum(values) / len(values)


def neighborhood_average(attitudes: list[float], index: int, radius: int = 2) -> float:
    n = len(attitudes)
    peers = []
    for offset in range(-radius, radius + 1):
        if offset == 0:
            continue
        peers.append(attitudes[(index + offset) % n])
    return mean(peers)


def run_toy_simulation(peer_influence: float, stubbornness: float, seed: int) -> float:
    rng = random.Random(seed)
    n_agents = 60
    n_treatment = 30
    attitudes = [rng.gauss(0.0, 0.55) for _ in range(n_agents)]
    baseline = list(attitudes)
    family_background = [rng.gauss(0.0, 0.20) for _ in range(n_agents)]
    treated = [i < n_treatment for i in range(n_agents)]

    for step in range(8):
        updated = list(attitudes)
        for i in range(n_agents):
            peer_avg = neighborhood_average(attitudes, i)
            exposure = 0.18 if treated[i] and step < 3 else 0.0
            institutional_push = 0.03 if treated[i] and step in (1, 4) else 0.0
            peer_term = peer_influence * (1.0 - stubbornness) * (peer_avg - attitudes[i])
            anchoring_term = stubbornness * 0.10 * (baseline[i] - attitudes[i])
            background_term = 0.04 * family_background[i]
            noise = rng.gauss(0.0, 0.015)
            updated[i] = attitudes[i] + exposure + institutional_push + peer_term + anchoring_term + background_term + noise
        attitudes = updated

    treatment_change = mean(
        [attitudes[i] - baseline[i] for i in range(n_agents) if treated[i]]
    )
    control_change = mean(
        [attitudes[i] - baseline[i] for i in range(n_agents) if not treated[i]]
    )
    return treatment_change - control_change


def generate_grid() -> list[tuple[float, float, float]]:
    peer_values = [round(x * 0.2, 1) for x in range(6)]
    stubbornness_values = [round(x * 0.2, 1) for x in range(6)]
    rows: list[tuple[float, float, float]] = []
    base_seed = 314159

    for stubbornness in stubbornness_values:
        for peer_influence in peer_values:
            outcomes = [
                run_toy_simulation(peer_influence, stubbornness, base_seed + rep)
                for rep in range(24)
            ]
            rows.append((peer_influence, stubbornness, mean(outcomes)))
    return rows


def write_csv(rows: list[tuple[float, float, float]]) -> None:
    with CSV_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["peer_influence", "stubbornness", "outcome"])
        for peer_influence, stubbornness, outcome in rows:
            writer.writerow([peer_influence, stubbornness, f"{outcome:.6f}"])


def write_tex() -> None:
    TEX_PATH.write_text(
        r"""\documentclass[tikz,border=2pt]{standalone}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\begin{document}
\begin{tikzpicture}
\begin{axis}[
  width=12.8cm,
  height=9.0cm,
  view={0}{90},
  xlabel={Peer influence},
  ylabel={Agent stubbornness},
  xmin=-0.1, xmax=1.1,
  ymin=-0.1, ymax=1.1,
  xtick={0,0.2,0.4,0.6,0.8,1.0},
  ytick={0,0.2,0.4,0.6,0.8,1.0},
  enlargelimits=false,
  axis on top,
  colormap={grayscale}{
    rgb255(0cm)=(255,255,255);
    rgb255(1cm)=(0,0,0)
  },
  colorbar,
  colorbar style={
    title={Mean treatment--control\\attitude shift},
    yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2}
  },
  point meta min=0.00,
  point meta max=0.65,
]
\addplot[
  matrix plot*,
  mesh/cols=6,
  point meta=explicit,
] table[col sep=comma,x=peer_influence,y=stubbornness,meta=outcome] {figures/css_sensitivity_illustration.csv};
\end{axis}
\end{tikzpicture}
\end{document}
""",
        encoding="utf-8",
    )


def compile_pdf() -> None:
    cmd = [
        "latexmk",
        "-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-outdir=figures",
        str(TEX_PATH.relative_to(PROJECT_ROOT)),
    ]
    subprocess.run(cmd, cwd=PROJECT_ROOT, check=True)
    for suffix in (".aux", ".fdb_latexmk", ".fls", ".log"):
        artifact = FIGURES_DIR / f"{OUTPUT_STEM}{suffix}"
        if artifact.exists():
            artifact.unlink()


def main() -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    rows = generate_grid()
    write_csv(rows)
    write_tex()
    compile_pdf()
    if not PDF_PATH.exists():
        raise SystemExit("Expected figure PDF was not produced.")


if __name__ == "__main__":
    main()
