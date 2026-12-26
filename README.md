English | [日本語](README.ja.md)

# What does the multiplication table remember?

> To recognize one, we must count to two.
>
> [Post by Marek Španěl (@maruksp)](https://x.com/maruksp/status/2136334195412840905) / [Original paper on Zenodo](https://zenodo.org/records/25613490)

A reader came across these words and asked ChatGPT whether they were about human perception.

The conversation eventually came down to a puzzle.
Three points give us seven nonempty subsets.
Suppose we erase the names of the seven sets and give you only their multiplication table.
Can you tell which sets contain just one point?
Can you even tell which points belong to each set?

**This repository records how a reader's question led several AI systems to collaborate on a mathematical draft.**
The reader posed the questions and coordinated the reviews.
ChatGPT wrote the exposition and the draft.
The publisher's role is to document and share the exchange.
The draft lists no human author, and the publisher makes no guarantee of mathematical correctness or novelty.
The draft has not been peer reviewed.

## How to read

- [Follow the question as it changed](story.en.md). Read about the counterexamples, an explanation we had to withdraw, the claims that survived, and who checked what.
- [Try to tell the seven sets apart](https://5gmt.github.io/what-the-product-remembers/demo.html?lang=en). Recover membership from a multiplication table in your browser. You can also save [demo.html](demo.html) and open it offline.
- [Read the mathematical draft](note/power-magmas-v1.1.pdf) (English, 10 pages). The main theorem is on p. 2 and the core of the proof is on pp. 3–4.
- [Explore the finite checks](note/checks-v1.1.md). The guide explains the exhaustive tests on small tables and the calculations that count cyclic points.

## Where it landed

To multiply two sets, multiply each point in the first set by each point in the second.
Record each distinct output just once.
With that rule, no test can recognize singletons (sets containing exactly one point) in every multiplication table.
If every product gives the same point, we can swap the labels of a singleton and a two-point set without changing the table.

What if we fill each cell of the original table independently, choosing each point with equal probability?
This gives a uniformly random finite magma. Its nonempty subsets, with the multiplication just described, form its power magma.
The draft claims that **one fixed formula correctly decides inclusion for every pair of nonempty subsets** with probability tending to 1 as the number of points grows.

The draft also claims that with probability tending to 1, the table of set products determines the original multiplication up to isomorphism.
Every product-preserving bijection to another power magma comes from a unique isomorphism of the underlying magmas. Where the points go determines where every set goes.
The power magma is also rigid with high probability. The only way to relabel it while preserving all products is to leave every label in place.

A single exception rules out a guarantee for every table.
How common those exceptions are among large tables is a separate question.

## Reproduce locally

From the repository root, run the checker with Python 3.10 or later. It uses only the standard library.

```sh
python3 note/check-power-magmas.py
```

Compare the result with the [expected output](note/checks.txt).
These checks cover finite examples. The asymptotic claims rely on the [arguments in the draft](note/power-magmas-v1.1.tex).

## Scope and provenance

The link to Španěl's original paper identifies the starting point.
The discussion here developed separately from his work. He has neither reviewed nor endorsed it.
[Who checked what](story.en.md#who-checked-what) summarizes the contributions and the limits of the checks. The full conversations and reviews are not reproduced here.

If you spot an error or know of closely related prior work, please report it with the relevant section or formula number in the draft and a counterexample or a precise reference to the literature.
