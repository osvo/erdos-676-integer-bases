# Few exceptions to the integer-square representation of Erdős

**Juan Camilo Osorio-Oviedo** · [Manuscript (PDF)](paper/upper.pdf) · [LaTeX source](paper/upper.tex)

This is a partial result on the [Selfridge–Wagstaff variant of Erdős problem 676](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/676.lean). In every interval of $H\ge2$ consecutive positive integers the number of integers without a representation

$$ n=ak^2+b,\qquad a\ge1,\quad k\ge2,\quad 0\le b<k $$

in integers is

$$ O\!\left(H\exp\!\left(-\frac{\sqrt{\log H}}{1600}\right)\right). $$

The implied constant is absolute. The proof works even with $a\ge2$, $k\ge3$ and $1\le b<k$. The saving exceeds every fixed power of the logarithm as $H$ tends to infinity. It leaves open both the infinitude of exceptions and a bound with a fixed power saving in $H$.

## How the bound works

Several bases may hit the same integer. We group bases $pm$ by a prime $p$ larger than all the small factors $m$. Conditioning on the small square moduli makes the groups independent in a complete residue system. The conditional second moment of each group is bounded by a constant times its first moment. We square a truncated product to detect integers with no hits and compare each term with its average on a finite interval.

[Erdős's original question](https://old.renyi.hu/~p_erdos/1979-22.pdf#page=2) distinguishes prime bases and arbitrary integer bases. The [prime-base theorem of Howe, Huffman, Kohlmeyer and Kruer](https://hexagonmath.org/pdf/2611.00750v1) gives a different order of magnitude for that problem. Related work includes [Zeraoulia's barrier criterion and computations](https://doi.org/10.5281/zenodo.21560330) and the [general density and concentration estimates for square moduli](https://itsdavis.com/solved-conjectures/results/erdos-676-square-density/proof/). No priority claim is made for the numerical examples.

## Verification and attribution

The proof is analytical and does not rely on computation. The accompanying Python program checks the residue equivalence, the moment estimates for selected small parameters and the arithmetic in the contraction inequalities. It requires Python 3.10 or later with only the standard library.

~~~text
python checks/moments.py
~~~

The program checks 14,768 conditional moment cases and 746,324 residue comparisons. It does not establish the asymptotic theorem. The paper can be rebuilt by running pdfLaTeX twice on the source with a TeX Live installation that includes the listed packages. SHA256SUMS records the distributed files.

Juan Camilo Osorio-Oviedo directed the research. OpenAI Codex developed the proof and drafted the manuscript. A separate AI reviewer checked the argument and wrote the finite checks. The analytical theorem has not been formalized in Lean. No human mathematical review or peer review is claimed.
