# 04 Coding in Stata, R and Python

**Before sharing** · Use invented examples or confirm that the specific service and settings are permitted. Check papers, codebooks, comments and logs too. Remove identifying details and secrets. If unsure, keep the material offline.

**Mia's goal:** run an event-study regression of teen employment on minimum wage increases, in R, and understand every line.

You don't need to be an expert programmer to use AI for code. You do need to read the code well enough to check it, and to run it yourself.

## Hand over / keep

| Hand over to the AI | Keep for yourself |
|---|---|
| Writing a first draft of a script | Choosing the specification and estimator |
| Explaining code line by line | Running it and reading the output |
| Translating between Stata, R and Python | Checking defaults that differ between languages |
| Reading an error message and suggesting a fix | Making sure the fix doesn't change the method |
| Writing tests on a small example | Deciding what the right answer for the example is |

## Five prompts that cover most needs

### Write

```text
In R with fixest, estimate an event study of log teen employment on years
relative to a county's first minimum wage increase (-5 to +5, omit -1),
with county and year fixed effects, standard errors clustered by state.
Data: data/clean/county_panel.csv, columns: county_fips, state_fips, year,
teen_emp, first_increase_year (NA if never treated).
Comment each line. Save the plot to output/figures/event_study.pdf.
```

### Explain

```text
Explain this code line by line for someone who knows econometrics but is new
to R. For each function, say what it does and which defaults matter.
```

### Translate

```text
Translate this Stata do-file to R (fixest) and to Python (pyfixest or
statsmodels). After each translation, list every default that differs from
Stata (standard errors, singleton handling, missing values, weights).
```

### Debug

```text
This script fails with the error below. Explain the cause in one sentence,
then give the smallest fix. Don't rewrite anything else.
[paste the code and the full error]
```

### Test

```text
Write a small simulated dataset where the true treatment effect is -0.05,
run my estimation code on it, and check it recovers roughly -0.05.
```

## Know the modern methods, and let the AI explain them

For staggered treatment timing, two-way fixed effects can be biased. Ask the AI to explain the alternatives (for example Callaway and Sant'Anna, Sun and Abraham, de Chaisemartin and D'Haultfœuille, Borusyak, Jaravel and Spiess) and which software packages implement them in your language. Then check the package documentation yourself: package names, function arguments and defaults change between versions, and the AI may remember an old version.

**Read one line first** · In Python, `year == 2007` checks whether a value equals 2007. For 2002 the answer is false. If an edit changes the year, check the sample, title, caption and export name together. *Reading Python for Research* shows the full filter.

## Check

- [ ] You ran the code yourself, from a fresh session
- [ ] It recovers the right answer on a simulated example
- [ ] Clustering, fixed effects, weights and sample match what you intended
- [ ] Package and function names exist in the current documentation
- [ ] You can explain every line to your advisor

## Watch out

- **Invented functions or arguments.** If something looks unfamiliar, look it up in the package documentation.
- **Silent defaults.** Different languages handle missing values, singletons and standard errors differently.
- **Over-eager fixes.** When debugging, an AI may change the model to make an error go away. Ask for the smallest fix, and read the diff.

To learn enough Python to check AI code, see [Python for Beginners](https://github.com/ningzhanglab/Python-for-Beginners).
