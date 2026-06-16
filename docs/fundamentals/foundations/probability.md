# Probability — primer

## Why you need it

Every clinical prediction model is a conditional probability. Every
diagnostic test is a conditional probability. Every screening decision
weighs prior prevalence against test characteristics. You can build a
career not deriving anything from scratch, but you cannot read a methods
section without the vocabulary.

## Bayes' rule, the form you'll actually use

For a binary disease state \(D\) and a binary test result \(T\):

\[
P(D \mid T^+) = \frac{P(T^+ \mid D) \cdot P(D)}{P(T^+)}
\]

In words: the post-test probability equals the prior, scaled by the
likelihood ratio.

**Worked example.** A test with 95% sensitivity and 95% specificity for a
disease with 1% prevalence. Naive reading: "95% accurate, so a positive
result means 95% chance of disease."

Actual calculation:

\[
P(D \mid T^+) = \frac{0.95 \cdot 0.01}{0.95 \cdot 0.01 + 0.05 \cdot 0.99} \approx 0.16
\]

The positive predictive value is 16%, not 95%. This is **base-rate
neglect**. Population-level screening tests for rare conditions produce
many false positives even when the test characteristics look excellent.
The
[USPSTF screening recommendations](https://www.uspreventiveservicestaskforce.org/)
exist mostly to fight this trap.

## Independence and conditional independence

Two events \(A\) and \(B\) are **independent** when \(P(A,B) = P(A)P(B)\).
Two test results are **conditionally independent given disease state**
when, given that a patient has (or doesn't have) the disease, the two
tests don't influence each other's outcomes.

Almost no two clinical tests are conditionally independent. Naive Bayes
in clinical decision support is therefore *wrong* by construction, even
when it predicts well. This isn't a deal-breaker, but it should make you
cautious about combining test results by multiplying likelihood ratios.

## Distributions you'll meet

| Distribution | Where it shows up |
|--------------|-------------------|
| Binomial | "k successes in n trials"; sample-size calculations. |
| Poisson | Counts of rare events per patient-time. |
| Negative binomial | Over-dispersed counts (most real EHR count data). |
| Normal (Gaussian) | Continuous biomarkers, model errors. |
| Log-normal | Lab values that are strictly positive and skewed. |
| Exponential | Time-to-event under constant hazard. |
| Weibull | Time-to-event with hazard that changes over time. |
| Beta | Priors over a probability. |
| Dirichlet | Priors over a categorical distribution. |

## Maximum likelihood vs. Bayesian estimation

The two big estimation paradigms:

- **MLE** — pick the parameters that maximise the likelihood of the data.
  Frequentist confidence intervals come from the curvature of the
  log-likelihood at the maximum.
- **Bayesian** — start with a prior, update with the data via Bayes'
  rule, report the posterior. Credible intervals come from quantiles of
  the posterior.

Most regression models you'll fit (`glm` in R, `statsmodels` in Python,
`logistic_regression` in sklearn) are MLE. Most modern Bayesian work uses
[Stan](https://mc-stan.org/) or [PyMC](https://www.pymc.io/) under the
hood.

## What you should be able to do after this primer

- Apply Bayes' rule to a screening-test question.
- Recognise the base-rate neglect trap in a press release about a new
  diagnostic.
- Identify a count outcome that needs Poisson or negative-binomial
  modelling rather than Gaussian.
- Tell MLE and Bayesian estimation apart in a methods section.

## Where to next

[Linear algebra](linear-algebra.md) — the next ML foundation chapter.
