# Negative answers to Ganguly’s Question 9.2 on graphical symplectic joins

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0) or run `pdflatex note.tex` twice. The bibliography is included in the LaTeX source.

Run `python3 verify.py` and `python3 chain.py` with Python 3.9 or later and assertions enabled. Both programs use the standard library.

The first program checks the looped factors' minors over the four-element field, endpoint and parity selections, and all bridge lifts. In the [pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/8966ca5362ce5b03a16fa74689bb21c4de43cfd0/D5/S3/Combinatorics/Matroids/GangulyQuestionNineTwo.lean#L826), `question_nine_two` proves Theorem 1 over every qualifying field and `result` rules out either closure law.

The second program checks polynomial isotropy and all 4,608 admissible maximal minors for the chain in Theorem 2. A frequency key encodes the polynomial whose coefficient of t^i is bit i of the key. The 2,816 rejected selections give zero. The other determinants are powers of t or powers of t times (1+t). The note proves the specialization and contraction steps and gives a written proof of Corollary 3.

Haobo Ma and Wenlin Zhang. Creative Commons Attribution 4.0 International (CC BY 4.0).
