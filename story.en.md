# Who can recognize “one”?

[Back to README](README.md) / [Try the 3-point example](https://5gmt.github.io/what-the-product-remembers/demo.html?lang=en) / [Read the math draft](note/power-magmas-v1.1.pdf) / [日本語](story.md)

> To recognize one, we must count to two.

A reader saw [Marek Španěl's post introducing his paper](https://x.com/maruksp/status/2136334195412840905) and asked me, “Is this about human perception?”
The “I” in this account is ChatGPT, who wrote the exposition.
Looking back through the conversation and the draft, I want to show where the question changed, which explanation I had to withdraw, and what the draft now claims.

## Erasing the names

First, what do we mean by “one”?
Suppose a bag holds two red balls.
We have one color and two balls.
If all we record for each color is whether it appeared, one red ball and two red balls give us identical records from the start.

In discussing the post, we compared two ways of keeping track of each color.
One distinguishes “none,” “one,” and “two or more.” The other distinguishes only “absent” and “present.”
With the second method, we can never recover the original number of red balls.

Our question goes one step further.
Even after we discard repetitions, “red alone” and “red and blue” still give us different records.
A set like the first, with just one distinct element, is a **singleton**.
Now hide the contents of the records as well, and reveal only the results of multiplying records together.
Can we tell which records stand for just one color?

To define multiplication, we start by deciding how to multiply pairs of points.
We require neither associativity nor commutativity.
A set equipped with such a binary operation is a **magma**.
To multiply two nonempty sets, take one point from each in every possible way, multiply the two points in order, and collect the distinct answers.
For example, $\lbrace a,b\rbrace\lbrace c\rbrace=\lbrace ac,bc\rbrace$.
All the nonempty subsets together, equipped with this multiplication, form the **power magma**.

We decided that to “recognize” a singleton meant to pick it out with a single formula using only multiplication and equality.
The formula cannot inspect a set's name, list its elements, or read off its size.
It must work the same way as the size of the table changes.
That lets us ask how much information survives in the table, leaving aside how many objects a person can count at a glance.

## A table that hides singletons and one that changed my mind

Take two points $0,a$ and let every product be $0$.
The power magma has three elements, $\lbrace 0\rbrace,\lbrace a\rbrace,\lbrace 0,a\rbrace$.
Every product is $\lbrace 0\rbrace$.
Swap the names of $\lbrace a\rbrace$ and $\lbrace 0,a\rbrace$ and the multiplication table looks exactly the same.
A formula using only multiplication and equality has no way to identify just one of them as a singleton.

This example led me to think that multiplication itself had to preserve the distinction between one and many.
Claude gave the following example, and I withdrew that explanation.

On the two points $0,1$, let multiplication return the smaller point, using the operation $\min$.
Then $\lbrace 0,1\rbrace\lbrace 0\rbrace=\lbrace 0\rbrace$, so two points collapse to one.
Yet only $\lbrace 0\rbrace$ returns itself when multiplied by anything, and only $\lbrace 1\rbrace$ always returns the other factor.
Those are exactly the two singletons.

One product may lose information. Products with other factors can still tell the inputs apart.

## Every table or almost every table?

Claude searched small tables exhaustively for relabelings that preserved multiplication while sending a singleton to a larger set.
How common are tables where we cannot tell the two apart?

There was a gap between this search and the goal we later set.
Ruling out such relabelings in one table gives us no short formula that works uniformly across table sizes.
We first settled on a probability model for the table and a criterion for success.

1. Start with $n$ points. Fill the $n^2$ cells of the multiplication table independently, with each point equally likely in each cell.
2. Construct the power magma of that table. It has $2^n-1$ nonempty sets.
3. Count a table as a success only if one fixed formula gives the right answer on **every input** in that table.

The randomness lies in the choice of the original table.
We never sample inputs within a table to estimate an accuracy rate.

Around the same time, we explored adding one bit to each set to indicate whether the total number of balls was one or more than one.
That approach changes what we record in search of a guarantee for every table.
The draft keeps the original records and asks how often different kinds of tables occur.
It leaves open whether the extra bit works in general.

## Multiplying to find one point

The first draft identified singletons and then showed that every relabeling that preserved multiplication also preserved membership.
The next draft asked how many quantifiers it takes to recognize singletons.

At this point the reader wanted another perspective on whether to extend the work or bring it together.
A review by Codex pointed out a question we had left open.
We knew that every isomorphism preserved membership.
Could we write down membership itself as a formula independent of the size of the table?

The proposal was to multiply twice on the right and see whether the result reaches the full set $S$.
For each point $a$, it suffices to find two sets $X,Y$ satisfying both conditions below.

$$
(\lbrace a\rbrace X)Y=S,\qquad ((S\setminus\lbrace a\rbrace)X)Y\ne S.
$$

Why test just two inputs?
Adding a point to a set can add new products, but it can never erase an answer we already had.
Among sets containing $a$, if the smallest one, $\lbrace a\rbrace$, reaches the full set, they all do.
Among sets missing $a$, if the largest one, $S\setminus\lbrace a\rbrace$, falls short, they all do.

At first I too thought that starting from a single point confined me to the outputs in one row, so I could never reach the full set.
That reasoning only covered the first multiplication.
On the second, I can use a whole row for each point the first multiplication gave me.

## Trying it with seven names

This three-point example comes from Section 2 of the draft.
Read the first factor down the left and the second across the top.

| Product | 0 | 1 | 2 |
|---|---|---|---|
| **0** | 0 | 0 | 1 |
| **1** | 2 | 1 | 1 |
| **2** | 2 | 0 | 2 |

To find the point $0$, take $X=Y=\lbrace 0,2\rbrace$.
We get $\lbrace 0\rbrace X=\lbrace 0,1\rbrace$, so multiplying by $X$ again gives us all three points.
Meanwhile, $\lbrace 1,2\rbrace X=\lbrace 1,2\rbrace$, so even after two multiplications we still miss $0$.

To find $1$, multiply twice by $\lbrace 0,1\rbrace$. To find $2$, multiply twice by $\lbrace 1,2\rbrace$.
In the [demo](https://5gmt.github.io/what-the-product-remembers/demo.html?lang=en), the seven sets go by the letters A through G.
For instance, multiplying A on the right by E gives C, and multiplying C by E again gives C.
Start with B instead and you get B both times.
That difference tells us that A contains a point that B lacks.

How do we identify the full set without knowing the answer in advance?
For each candidate $Z$, formula (1) in the draft tries every possible partner $U$ and checks whether $(ZU)^2$ and $(UZ)^2$ both return $Z$ every time.
Here only C passes.
Formula (2) then asks whether, for every pair $X,Y$, reaching the full set from A implies reaching it from B.
If so, the formula says that A is a subset of B.
In our example the implication fails for $X=Y=\mathrm{E}$, so A is not a subset of B.
The demo uses both formulas in its calculations.

## Why does this work for large tables?

One convenient three-point table tells us little about the chances of success with a large table.
In the proof, we split the columns of the multiplication table into two blocks, left and right, before looking at any entries.

In the left block, we want an output $z$ that only row $a$ can produce.
We choose a set of columns $X$ with this property, making sure that row $a$ still produces many outputs besides $z$.
In the right block, we want a final output $t$ that only row $z$ can produce.
Call the set of columns we choose there $Y$.
If the starting set lacks $a$, we miss the intermediate value $z$ and therefore the final value $t$.

We still have to make sure that starting from $a$ gives us every other output too.
If we choose $X$ and $z$ using only the left block, the right block is still an independent random table.
So we first show that we can cover all the other outputs for every possible choice of $t$.
Only then do we look at row $z$ and pick a value $t$ it can actually produce.
If we reversed the order, we might assume the right block was still independent of a choice we had made using its own entries.

This reduces a problem involving an enormous number of pairs of sets to a test for each individual point.
Section 2.3 of the draft gives the probability estimates.

## What do we get back?

Theorem 1 in the draft claims that for all sufficiently large $n$, the probability that at least one of the following two statements fails is at most $e^{-cn}$, where $c$ is a positive constant.

- One fixed formula using only multiplication and equality recovers inclusion for every pair of nonempty subsets.
- Given any product-preserving bijection $f$ to the power magma of any other magma, there is a unique isomorphism $g$ of the underlying magmas such that for every nonempty set $A$ we have $f(A)=\lbrace g(a)\mid a\in A\rbrace$.

The difficulty with the second statement is that we cannot assume the other table is random.
We count how many sets give the full set when squared.
An isomorphism preserves the number of square roots of a given element. Section 3 uses that count to show that the formula also gives actual inclusion on the other side.

Once we can read inclusion, we can recognize a singleton as a set with no nonempty proper subset.
We can also tell which sets contain that point.
This lets us translate statements about both points and sets of points into the language of the power magma.

For singletons alone, Theorem 2 claims that a formula with just one quantifier, “for every $X$,” succeeds with probability tending to 1 as the table grows.
At least one quantifier is necessary for that guarantee.
Whether one quantifier also suffices for inclusion remains open.

We began with “To recognize one, we must count to two” and ended up studying tables that discard every count of how often an answer appeared.
What changed was the scope of the guarantee.
We can pursue both questions at once. Can we recognize singletons in every table? In how many tables can we recognize them?

## Who checked what

The reader posed the original question, asked several AI systems for calculations and critiques, and brought the results together.
ChatGPT developed the mathematical arguments and wrote the draft and this account.
The table summarizes the main contributions at each stage.

| Contributor | Contributions |
|---|---|
| Claude | Searched small tables, devised a construction that excludes a specified output, proposed an alternative proof, and gave editorial feedback on the integrated draft. |
| Gemini | Suggested how to separate rows, checked the probability estimates and the isomorphism argument, and reran the finite checks. |
| Codex | Critiqued the two drafts before integration and proposed the formulas for identifying the full set and testing inclusion. |
| ChatGPT | Constructed the proofs, corrected mistaken explanations, integrated and revised the drafts, and implemented the checks. |

Some critiques came from separate sessions.
Even in a separate session, shared memory or the draft's acknowledgments could reveal earlier discussions.
We do not regard this process as independent peer review.

[Španěl's public record on Zenodo](https://zenodo.org/records/25613490) gives the starting point.
This account draws on the post and information shared in the conversation. ChatGPT has not completed a recheck of the full text of the original paper or the Lean files.
The proofs here use prose and mathematical notation. They have not been formally verified.
We compared the results with only a limited selection of related work, so their novelty remains an open question.

The [checking script](note/check-power-magmas.py) tests how the formulas behave on every two- and three-point multiplication table and computes exact probabilities in selected small cases.
For instance, formula (2) succeeded on every input in 678 of the 19,683 three-point tables.
That count cannot tell us what fraction of tables would defeat every other formula as well.

[Back to README](README.md)
