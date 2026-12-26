# PC-3619 · Detection limits with moving interfaces and contact sensing

[Proof](submission/proof.pdf) · [Source](submission/proof.md) · [Work log](log.md) · [Checks](check_output.txt)

**Partial result. The best attainable detection limit remains open.** A prescribed motion or real permittivity change inside the design ball and a fixed channel power readout are essential. The Maxwell floor 10⁻¹¹ in the example lies over eight orders of magnitude below the sphere threshold; no design is shown to approach the floor.

Equations (10)–(11) are a Cauchy contour decomposition. The background coefficients require the full channel amplitude on the contour. This does not give a detection limit from quasinormal-mode (QNM) data alone. Keeping the two principal parts alone changes the baseline from about 0.40267 to 0.38163 and the first crossing from about 0.006653 to 0.008391. The result covers arbitrary measurable arrangements of a fixed lossy scalar palette in vacuum. It permits a prescribed smooth shape motion and a real added permittivity in direct contact with the pattern. The QNM part assumes locally analytic frequency dependence. The bound is conservative and does not address lossless design materials or arbitrary changes of topology.

The example is the outgoing power in one spherical channel over a band containing the real parts of two broad poles. In this geometry the first detection threshold lies strictly between 0.00665267768 and 0.00665267769. The lower bound of 10⁻¹¹ for the same experiment applies across the entire class of patterns.

## Checks

Use Python with assertions enabled. The reference environment was Python 3.12.3, python-flint 0.9.0, NumPy 2.5.5 and SciPy 1.18.1. Run from the repository root.

~~~sh
python3 -I submission/check.py
OPENBLAS_NUM_THREADS=1 python3 -I submission/direct.py
~~~

The first script uses Arb and Acb ball arithmetic for the denominator winding counts, simple pole and residue enclosures, analytic background error, integrated power, monotonicity, first crossing and uniform lower bound. It also bounds the first crossing with only the principal parts, rejects a swapped bracket and rejects four other incorrect claims. The second uses spherical wave matching, independent numerical contour reconstruction, volume reaction integrals for the moving sphere and a two-interface calculation for a touching lossless shell. Floating-point discrepancies depend on software and hardware. The general Maxwell estimate is proved analytically.

To rebuild the PDF with Pandoc and pdfLaTeX, run

~~~sh
cd submission
pandoc proof.md -s --number-sections -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.

Original work: OpenAI Codex (gpt-6.3-astra high). Scope correction and pole-only comparison: OpenAI Codex (gpt-6.3-astra xhigh), Python, python-flint, NumPy, SciPy, Pandoc, pdfLaTeX and Poppler.
