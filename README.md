# Iron Neon QuotaBench

**How much Antigravity quota did the same coding task use on Free, Jio Pro trial and Paid Pro accounts?**

The Free run took **5 minutes 21 seconds**. Both Pro runs finished in about a minute. All three solutions passed the same 200 tests in a separate offline check.

Aman Verma ran this independent pilot in India on 17 December 2026. Each account received the same ALGO-20 assignment through the Antigravity CLI, requesting Gemini 4 Hydrogen Medium. With **one run per account**, the results describe this experiment only. They cannot establish typical speeds, fixed plan limits or the effects of Iron Neon orchestration.

[Inspect the data](results/pilot.json) · [Check the calculations offline](#check-the-calculations-offline) · [Run the benchmark](#run-the-benchmark) · [Cite this work](#citation) · [Licensing](#licensing)

## Results

| Account label | Elapsed | CLI duration | Reported tokens | Weekly drop | Five-hour drop | Offline tests |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Free | 320.82 s | 315.06 s | 55,276 | 5.3902 pp | Unreported | 200/200 |
| Google AI Pro trial via Jio | 60.41 s | 52.91 s | 42,102 | 0.1905 pp | 0.7621 pp | 200/200 |
| Paid Google AI Pro | 66.60 s | 59.72 s | 45,204 | 0.0986 pp | 0.3945 pp | 200/200 |

**pp** means percentage points of the remaining quota meter. A smaller drop means the run used a smaller share of that account's displayed allowance. Free returned only a weekly Gemini bucket. Its missing five-hour reading is not a zero.

### What stood out

- **Elapsed time.** Free took 5.31 times as long as the trial and 4.82 times as long as Paid Pro. Free recorded about 22% more total tokens than Paid Pro. These observations alone cannot explain the timing gap.
- **Quota visibility.** The Paid Pro five-hour meter displayed 100% both times. The underlying fraction went from 1.000000 to 0.996055, revealing a drop of about 0.3945 percentage points.
- **Correctness.** The agents initially reported passing tests. On 18 December, a separate offline check ran the original tests against copies of each account’s five completed modules. All three suites passed. Equal test scores do not establish identical code quality, algorithm choice or tool use.
- **Trial versus paid.** The trial run used about 1.93 times the share of its weekly meter that the paid run used. Each run had a different token mix. This ratio describes those two observations only.

### Raw readings as percentages

These are the CLI's fractional readings multiplied by 100 and rounded for display. The [JSON data](results/pilot.json) retains the original numeric precision.

| Account | Weekly before | Weekly after | Five-hour before | Five-hour after |
| --- | ---: | ---: | ---: | ---: |
| Free | 100.000000% | 94.609761% | — | — |
| Jio trial | 92.710853% | 92.520332% | 100.000000% | 99.237949% |
| Paid Pro | 98.103118% | 98.004484% | 100.000000% | 99.605459% |

### Token breakdown

| Account | Input | Output | Thinking | Cache reads | CLI total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Free | 49,080 | 6,196 | 2,674 | 195,726 | 55,276 |
| Jio trial | 35,026 | 7,076 | 3,465 | 116,102 | 42,102 |
| Paid Pro | 38,704 | 6,500 | 2,821 | 154,211 | 45,204 |

For these three responses, the reported total equals input plus output. Thinking and cache reads are shown separately. Adding them again would misstate the CLI total. Token counts are not interchangeable with quota charges.

## Methodology

### The task

[ALGO-20 v1](ALGO-20/SPECIFICATION.md) contains five Python modules, each with four stub functions and ten fixed test cases per function. The modules cover sorting, binary and linear search, arithmetic, sequences and text. Function signatures and docstrings specify the algorithms. Tests check return values, types and input mutation. They are visible to the agent.

Each account started with a byte-identical copy. The prompt required sequential implementation, local file editing and up to three full suite runs. It prohibited external dependencies, web access, subagents, MCP tools, Git operations and edits to the tests. These were prompt instructions. The experiment did not audit every internal tool call.

### How the pilot was run

The three runs used the same Mac and Antigravity CLI 1.5.32, in the order **Paid Pro → Jio trial → Free**. Each began in a fresh working directory with a new conversation. The [fixed prompt](ALGO-20/PROMPT.txt) was identical across runs.

The original runner captured `agy usage --json` immediately before and after each task. It invoked the following command from the working copy of the template.

```sh
agy --model gemini-4-hydrogen-medium --mode auto --sandbox \
  --disable-slash-commands --print-timeout 10m --output-format json \
  -p "$(cat PROMPT.txt)"
```

- **Elapsed time** came from a monotonic clock around the model subprocess. It includes startup and shutdown and excludes both quota checks. The CLI reported its own duration separately.
- **Quota** came from the `remaining_fraction` field of the `gemini-weekly` and, when available, `gemini-5h` buckets.
- **Token counts** came from the final JSON response. Each conversation recorded one user turn, which can include multiple model and tool calls.
- **Correctness** was checked against the unchanged test files. The original tests and instructions remained intact across all three runs.

The [pilot dataset](results/pilot.json) contains selected fields from the original summaries, conversation responses and quota snapshots. The [public runner](scripts/run_algo20.py) uses a shared template and saves a smaller measurement file for future experiments. The pilot predates that revision.

### Calculations

```text
quota drop (percentage points) = 100 × (remaining before − remaining after)
elapsed ratio                  = Free elapsed seconds ÷ comparison elapsed seconds
```

For example, the Paid Pro weekly reading fell from 0.9810311794281006 to 0.9800448417663574. The difference multiplied by 100 is 0.0986338 percentage points. All calculations use unrounded values.

<details>
<summary>Optional extrapolation — what if every run cost exactly the same?</summary>

Divide one by the weekly fraction consumed to estimate equivalent runs per full weekly meter. Multiply that figure by the observed CLI token total to express the same scenario in token equivalents.

| Account | Equivalent ALGO-20 runs | Equivalent reported tokens |
| --- | ---: | ---: |
| Free | 18.6 | 1.03 million |
| Jio trial | 524.9 | 22.10 million |
| Paid Pro | 1,013.9 | 45.83 million |

These are hypothetical linear projections. They assume no other activity, a stable allowance, identical token mix, immediate accounting and constant cost per run. They ignore shorter time windows. Small errors in a single reading can produce large changes when inverted. Do not quote these as Google's plan limits or as predictions for other workloads.

</details>

## Check the calculations offline

**No Google account, API key or quota is required.** From the repository root, run these commands with Python 3.10 or later. Both scripts use the standard library. They were checked with Python 3.13 on macOS.

```sh
python3 -B scripts/report.py
python3 -B scripts/test_offline.py
```

The first command checks the template fingerprint and prints the comparison from [pilot.json](results/pilot.json). The elapsed time ratios should be **5.31×** and **4.82×**. Add `--extrapolate` to display the hypothetical weekly equivalents.

The second command checks the starter, published arithmetic and export filter. It expects all 200 template cases to fail before implementation because the functions are stubs. A successful offline check ends with `OK`.

These commands let readers and automated reviewers verify the published arithmetic. The dataset excludes account logs and completed solutions, so reviewers cannot authenticate the account labels or regrade the original submissions from this repository.

## Run the benchmark

A live run consumes quota and allows the agent to edit files and execute generated code. Use an isolated environment with the [Antigravity CLI](https://antigravity.google/docs/cli/headless/), a supported sandbox and access to the requested model. Check the active account, billing source and overage settings first. Avoid other account activity and quota resets during measurement.

### 1. Run one assignment

Choose `free`, `trial` or `paid` to label the current login. The runner never switches accounts. For example, on a Free account, run the following command and confirm the label when prompted.

```sh
python3 -B scripts/run_algo20.py free
```

The runner creates a fresh working copy, captures both quota snapshots and submits one prompt. It sets a ten-minute CLI timeout with no automatic retry. Token use can vary. To check only the template without starting a live run, use `python3 -B scripts/run_algo20.py --check`.

### 2. Review and compare

Inspect the response and diagnostics in the printed run directory for permission denials, errors or unfinished work. To compare all recorded measurements, run the following command from the repository root.

```sh
python3 -B scripts/report.py private-runs/*/*/measurement.json
```

For an independent correctness check, review the five generated Python modules and copy only those modules into a disposable copy of [ALGO-20](ALGO-20/). From inside that copy, run `python3 -B -m unittest discover -s tests -q`. Record the test outcome separately from the CLI exit status.

Failed or interrupted attempts may leave only private logs. Include those attempts in any study. Flag unchanged meters, delayed updates, missing fields, resets or unrelated usage as inconclusive.

## Data and privacy

- [results/pilot.json](results/pilot.json) contains the date, CLI version, requested model, template fingerprint and three run records in execution order. The quota fields are fractions in [0, 1]. The optional five-hour fields are absent when unavailable.
- [scripts/common.py](scripts/common.py) computes the template digest from sorted relative paths, a null separator after each path and the SHA-256 bytes of each file. It extracts numerical fields from the CLI responses.
- [scripts/run_algo20.py](scripts/run_algo20.py) stores raw files under ignored `private-runs/`. Never publish that directory. Review any exported measurements before sharing. A Git ignore rule is not a security boundary.
- The public extract omits conversation IDs, email addresses, local filesystem paths, precise timestamps, reset times, raw model responses and CLI diagnostics. The shared prompt and tests are public by design.

## Limitations and next experiment

**Sample size.** One run per plan cannot establish typical performance, statistical significance or deliberate throttling. Fixed run order, changing service load, caching, retries inside a turn and network conditions could affect timing. A fresh conversation does not guarantee an empty cache.

**Accounts.** Labels came from the operator. The paid account was shared. The trial account belonged to a Google family group. Other activity or shared quota could not be ruled out. The runner recorded the requested model. The CLI response did not independently identify the backend model or verify plan entitlement.

**Scope.** The visible test suite is small and deterministic. It does not measure full repository engineering, UI quality or multi-agent coordination. [Google's plan documentation](https://antigravity.google/docs/plans/) describes variable limits. The observed meter readings apply to these runs on the test date.

**Future comparisons.** A follow-up study could verify the accounts independently, rotate the run order and repeat each condition across several sessions. Publishing individual observations alongside medians, ranges and failed attempts would help readers assess variability.

## About the author

**Aman Verma** ([LinkedIn](https://www.linkedin.com/in/aman-verma-85178537b/)) created Iron Neon QuotaBench to investigate how coding agents use subscription quota. The ALGO-20 pilot focuses on a question developers can check themselves using the same prompt, starter and tests.

This is an independent project with no affiliation with or endorsement by Google.

## Citation

For the pilot results, use this suggested citation.

> Verma, Aman (2026). *Iron Neon QuotaBench*. ALGO-20 v1 pilot, 17 December 2026. Software and dataset.

Citation tools can read [CITATION.cff](CITATION.cff). When sharing a chart or analysis, please identify the dataset and distinguish the three observations from any projections.

## Licensing

| Material | License |
| --- | --- |
| [Scripts](scripts/) and the entire [ALGO-20 template](ALGO-20/), including tests, prompt and specification | [MIT](LICENSE) |
| This README and the published [pilot dataset](results/pilot.json) | [Creative Commons Attribution 4.0 International](LICENSE-DATA.md) |

Copyright © 2026 Aman Verma. See [LICENSE-DATA.md](LICENSE-DATA.md) for attribution guidance and an example credit.
