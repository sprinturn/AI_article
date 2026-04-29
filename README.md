# LaTeX Article Project

This folder contains the original Markdown draft and a separate LaTeX project that builds the article into a PDF.

## Files

- `# From Measuring Society to Building Art.md`
  The original Markdown source. It is preserved unchanged.
- `main.tex`
  The LaTeX manuscript source.
- `references.bib`
  The BibLaTeX bibliography database used by `main.tex`.
- `build_pdf.sh`
  Shell script that compiles the article into PDF.
- `Build PDF.command`
  Double-clickable macOS launcher that runs the build script.
- `.vscode/tasks.json`
  VS Code build task named `Build Article PDF`.
- `build/`
  Build output directory. The final PDF is written to `build/article.pdf`.

## Build Methods

### 1. Double-click on macOS

Double-click `Build PDF.command`.

This opens a Terminal window, runs the build, and leaves the window open so you can inspect success or failure messages.

### 2. VS Code build task

Open this folder in VS Code, then run:

`Terminal` -> `Run Build Task...` -> `Build Article PDF`

The task runs `./build_pdf.sh`.

### 3. Manual Terminal command

From this folder, run:

```bash
./build_pdf.sh
```

## Output

The final PDF is copied to:

```text
build/article.pdf
```

LaTeX will also produce intermediate files inside `build/`, including `build/main.pdf`.

## Dependencies

You need a working TeX distribution with:

- `xelatex`
- `latexmk`
- `biber`
- `biblatex`
- `biblatex-apa`

Typical macOS options:

- `MacTeX`
- `BasicTeX` plus the required packages

## Notes on Bibliography Style

This project uses:

```latex
\usepackage[backend=biber,style=apa]{biblatex}
```

and therefore requires `biber` and the APA BibLaTeX style files. If your TeX setup is missing them, install the relevant TeX Live packages before rebuilding.

## Troubleshooting

If `latexmk` is missing, install a TeX distribution that includes it or add it to your PATH.

If `biber` is missing, install it through your TeX distribution.

If `biblatex-apa` is missing, install the TeX Live package for APA BibLaTeX support.

The build script does not install dependencies automatically.
