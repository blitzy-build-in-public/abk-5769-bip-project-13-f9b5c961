# 1. Executive Summary

## 1.1 Project Overview

`calculator.py` is a single-file Python 3 console program at the repository root: it reads two numbers typed at two prompts and prints their sum, difference, product and quotient, each labelled with the operation that produced it. Its users are anyone wanting a quick arithmetic check, and readers learning Python — the file is meant to be read, so its comments are part of the deliverable. It carries no `import` statement and runs as `python3 calculator.py`.

## 1.2 Completion Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion — 84% Complete
    "Completed Work (33.5h)" : 33.5
    "Remaining Work (6.5h)" : 6.5
```

| Metric | Value |
|---|---|
| Total Hours | 40 |
| Completed Hours (Baseline: Human with agentic-assist) | 33.5 |
| Remaining Hours | 6.5 |

Completion counts specification-scoped hours only: 33.5 of 40 = 83.75%, reported as 84%. The remaining 6.5 hours are Section 2.2's three items. Of the specification's 31 requirements, 28 are fully met, 3 partially, none unstarted.

## 1.3 Key Accomplishments

- Four operations on any two numbers read at run time, the first number as the left operand (`calculator.py`).
- Byte-exact output: two prompts, four labelled result lines in the request's order, three fixed messages, exit status 0 or 1.
- Three failure paths that print one line and a defined status instead of a traceback: unreadable input, zero divisor, quotient beyond float range.
- Division failures keep the three results already printed visible.
- A docstring per function plus four two-line explanations where the code cannot state its own intent.
- No `import` statement, nothing typed executed, and identical output on Python 3.13.18 and 3.14.4.

## 1.4 Critical Unresolved Issues

Six items are open: 3 of the 31 requirements are met in part, and 3 are accepted limitations.

| Issue | Impact | Owner | ETA |
|---|---|---|---|
| Two extreme operand classes surface CPython's exception instead of a defined line: an integer beyond binary64 range paired with a decimal (`OverflowError`), and a computed integer past the interpreter's 4300-digit integer-to-text limit (`ValueError`) — `calculator.py:50-52` | A user typing such operands sees a traceback and exit 1 instead of results; no documented case and none of the three specified failure paths is affected | Project owner: decide the behaviour, then implement it (3.5h) | Before next release |
| Interrupt behaviour is undefined: Ctrl-C ends the run by the signal, with CPython's traceback on stderr — `calculator.py:43-49` | A local operator sees the source path and exception class on abort; the exit status is neither 0 nor 1 | Project owner: ratify or define (1h) | Next planning cycle |
| The portability statement names Python 3.12.3, never exercised; verification ran on 3.13.18 and 3.14.4 | The 3.6+ floor rests on source inspection, not execution on an older interpreter | Project owner: run the transcript there (2h) | Before publishing the claim |
| Exit status 120 with an interpreter flush notice when stdout cannot be written | Outside the documented 0/1 vocabulary, but only where no message can reach the stream | Project owner: confirm as out of contract | None required |
| A very long integral literal reads differently across release lines: past 4300 digits it is `inf` on 3.11+ and exact on 3.6–3.10 | That one input class depends on the interpreter, not the program | Project owner: state the interpreter beside the transcript | None required |
| No automated regression gate exists — no test module, pipeline or linter, by design | A future edit has only the 13-case transcript behind it | Project owner: keep it as the release check | Ongoing |

## 1.5 Access Issues

No access issues identified: the program needs no credential, service, port, database, package registry or third-party API, and every check in this guide ran against the interpreter already on `PATH`.

## 1.6 Recommended Next Steps

1. [High] Decide and implement behaviour for the two extreme operand classes, so no accepted input ends a run with a traceback (3.5h).
2. [Medium] Decide and record interrupt behaviour, implementing a defined status if that is the choice (1h).
3. [Medium] Run the 13-case acceptance transcript on the interpreter the portability statement names (2h).
4. [Low] Adopt that transcript as the standing pre-release check, since no automated gate exists.
5. [Low] Record the delivered length and the four caught exception types beside the statements they refine.

# 2. Project Hours Breakdown

Hours are counted per specification requirement: the 33.5 hours completed below cover the delivered program and the execution evidence that proves each requirement, and the 6.5 hours remaining in Section 2.2 cover three items that need a decision or an interpreter that is not installed. Nothing outside the specification is costed.

## 2.1 Completed Work Detail

| Component | Hours | Description |
|---|---|---|
| Four arithmetic operations with the zero-divisor guard | 5 | `add`, `subtract`, `multiply`, `divide` as separate pure functions, true division, and a divisor test that catches `0`, `0.0` and `-0.0` before dividing (`calculator.py:15-36`); the first number read is the left operand for both non-commutative operations |
| Operand intake and conversion | 3.5 | `read_number` strips the line, tries `int()` then `float()`, and lets the conversion exception propagate to the one reporting site; integers stay integral so `5 + 3` prints `8`, not `8.0` (`calculator.py:4-12`) |
| Interaction shell, output contract and exit statuses | 7.5 | Two prompts written without a newline, four labelled result lines in the request's order, one shared `try` around both reads, the `__main__` guard as the only call to `main()`, and exit status 0 or 1 as specified (`calculator.py:39-66`) |
| Value-accurate reporting with no rounding or formatting | 1 | Results interpolated into bare f-strings so Python's own rendering is what the user sees, including `0.30000000000000004`, `-0.0`, `inf` and `nan`, all of which the specification records as expected output |
| Modelled failure-path and stdin-fault handling | 2 | The three specified failure paths — unreadable or exhausted input, zero divisor, quotient beyond float range — plus the two stdio faults a real terminal can produce (lost standard input, read error) caught in the reads handler, each producing the fixed line and a defined status with an empty stderr |
| Comment deliverable | 1.5 | One module docstring, one docstring per function, and four two-line comment blocks at the four places where the reason for the code is not visible in it; every claim re-proved behaviourally |
| Code conventions and single-file structure | 1.5 | PEP 8 naming, four-space indents, two blank lines between top-level definitions, a longest line of 78 columns, and one file at the repository root with no package directory |
| Portability work | 1 | Source kept clean at the Python 3.6 floor — f-strings only, no annotations, no newer syntax — and behaviour compared byte for byte on both interpreters present |
| Determinism | 1 | No clock, randomness, locale or environment read; repeated runs and piped input produce one identical byte stream |
| Security evidence for the no-execution posture | 2.5 | Confirmation that nothing typed is executed, that no file, socket, subprocess or environment value is touched, and that the security gate over the source finds nothing |
| Footprint and exclusion verification | 2.5 | One added file, no manifest, container, pipeline, configuration layer, test module, package or generated artefact, and the pre-existing `README.md` byte-identical to its base version |
| Acceptance suite and wider behavioural matrix | 6 | The 13 documented acceptance cases compared byte for byte, plus the wider matrix — accepted literal forms, rejected tokens, input-shape variants, invocation forms and the import surface |
| **Total** | **33.5** | |

## 2.2 Remaining Work Detail

| Category | Hours | Priority |
|---|---|---|
| Settle the two extreme operand classes: decide the intended behaviour, implement the defined line inside the guards the decision permits, re-run the acceptance transcript, and record the four types the reads handler catches (`calculator.py:46`, `:50-52`) | 3.5 | High |
| Decide and record interrupt behaviour, implementing a defined status if that is the decision (`calculator.py:43-49`) | 1 | Medium |
| Run the 13-case acceptance transcript on the interpreter the portability statement names, and record the result | 2 | Medium |
| **Total** | **6.5** | |

## 2.3 Estimation Basis and Confidence

Hours are per specification requirement, not per file touched, and they cover the verification a requirement needs before it can be called met — roughly a third of the completed total is execution and evidence rather than code. Confidence is high on the 33.5 completed hours, because each corresponds to behaviour observed at a named line of `calculator.py`. Confidence is medium on the 6.5 remaining hours: the 3.5-hour item needs a decision before its implementation size is known, and the 2-hour item depends on obtaining an interpreter that is not installed on the development host. Nothing outside the specification is costed. The specification sets no deployment target — the program runs from a shell in the repository root, with no build step, container, service or hosting — so no deployment hours exist; the only production-facing item is the interpreter run already counted above. Derivation: 33.5 completed + 6.5 remaining = 40 total hours, and 33.5 ÷ 40 = 83.75%, reported as 84%.

# 3. Test Results

Every check below was executed against `calculator.py` at its delivered state, on Python 3.13.18 and 3.14.4, with stdout, stderr and the exit status compared exactly. The project ships no test framework and no test module — by specification — so the checks were executed by a standalone script rather than a committed suite; the totals are what that run reported.

| Area / Category | Framework | Tests | Passed | Failed | Coverage | What This Proves |
|---|---|---|---|---|---|---|
| Documented acceptance transcript (13 cases × 2 interpreters) | Python subprocess harness, byte-for-byte compare | 26 | 26 | 0 | All 13 documented cases, both interpreters | Every documented case prints exactly the recorded bytes with its recorded exit status on both interpreters |
| Accepted operand forms | Python subprocess harness | 14 | 14 | 0 | Signed, underscore, padded, decimal, exponent, negative zero, non-finite, wide-integer and reversed-order operands | Python's own literal rules are honoured and integral operands stay integral |
| Rejected tokens | Python subprocess harness | 13 | 13 | 0 | Non-numeric, empty, whitespace-only, lone sign, grouped digits, hex, imaginary, double sign, incomplete exponent, malformed underscores | Every unparseable token yields one fixed error line, exit status 1 and an empty stderr |
| Failure shapes and stdin faults | Python subprocess harness | 3 | 3 | 0 | Second-operand failure, closed standard input, single operand | One message per run and no traceback on the modelled faults |
| Invocation forms and import surface | Python subprocess harness | 5 | 5 | 0 | Script, `-m` module form, absolute path from another directory, silent import, in-process `divide(10, 0)` | The three invocations are byte-identical and importing the module executes nothing |
| Determinism | Python subprocess harness | 1 | 1 | 0 | Three consecutive runs of the same input | Repeated runs produce one identical byte stream |
| Structure, portability floor and comment gates | AST parse, grep, `py_compile` | 7 | 7 | 0 | Six functions in specification order, no import/class/annotation node, Python 3.6 parse, 7 docstrings, 8 comment lines, no placeholder marker, longest line 78 columns | The file's shape, comment set and 3.6 floor hold as specified |
| Security and test-suite position | grep gate, `pytest --collect-only` | 2 | 2 | 0 | No `eval`/`exec`/import/file/network token; no test module collected | Nothing in the source can execute typed text, and the project carries no test module |
| **Total** | | **71** | **71** | **0** | | |

**Not Covered**

- **Execution on Python 3.6 to 3.12.** No interpreter older than 3.13 is installed, so the portability floor is established by parsing the source as Python 3.6 and by confirming there is no annotation and no syntax newer than an f-string. A human should run the acceptance transcript on the oldest interpreter they intend to support before relying on the claim.
- **The two extreme operand classes.** A 400-digit integer paired with a decimal, and two integers whose product exceeds the interpreter's integer-to-text limit, were exercised and their behaviour recorded, but no test asserts a defined outcome because none is specified yet — that is the first open item in Section 1.4 and the High-priority task in Section 2.2.
- **Interrupt handling.** Ctrl-C was observed to end a run by the signal, but no requirement exists for it and no test asserts a status.
- **Concurrent instances.** No test drives several runs against a shared resource; the program keeps no state and writes no file, so there is nothing shared for a concurrency test to regress.
- **Resource limits.** Behaviour under memory or file-size limits was not measured; the program holds one line of input and two numbers at a time.
- **An unwritable or closed stdout.** Observed once, outside the specified status vocabulary; not asserted.

# 4. Runtime Validation & UI Verification

The program's entire runtime surface is standard input, standard output and the process exit status. There is no screen, browser, server, service, database or external integration to drive, so the list below is the complete set of flows that exist — not a selection.

- ✅ Operational — Start-up and canonical run: `printf '5\n3\n' | python3 calculator.py` prints both prompts and the four labelled results, exits 0, writes nothing to stderr, on Python 3.13.18 and 3.14.4.
- ✅ Operational — Interactive session: driven through a real pseudo-terminal, both prompts are written before their reads and the same four result lines follow, exit 0.
- ✅ Operational — Zero-divisor path: `10` then `0` prints `Add`, `Subtract` and `Multiply` results before `Divide: cannot divide by zero`, exit 0.
- ✅ Operational — Quotient beyond float range: a 401-digit integer with `1` prints three exact integer results and then `Divide: result too large for a float`, exit 0.
- ✅ Operational — Unreadable or exhausted input: one prompt and one fixed error line, exit 1, empty stderr; a bad first line suppresses the second prompt.
- ✅ Operational — Closed standard input: the fixed error line and exit 1, no traceback.
- ✅ Operational — Import and alternate invocation: importing the module executes nothing, and the script, `-m` module form and absolute-path invocation produce byte-identical output.
- ⚠ Partial — Interrupt: Ctrl-C ends the run by the signal with CPython's traceback on stderr, so the exit status is neither 0 nor 1 and the source path is disclosed to the terminal.
- ❌ Failing — Extreme operands: a 400-digit integer with a decimal, or two integers whose product exceeds the interpreter's integer-to-text limit, end the run with a traceback and exit 1 after printing only the prompts.

**Never exercised at runtime:** nothing on this program's surface was left undriven except the two extreme operand classes above — which were driven and whose failing behaviour is the record — and the interpreter versions older than 3.13, which are not installed. There is no un-exercised integration, endpoint or screen, because none exists.

# 5. Compliance & Quality Review

## 5.1 Compliance Matrix

Each row is a deliverable of the specification, the requirement it answers, and where it stands now. Every status was established by running the program, not by reading it alone.

| # | Deliverable | Requirement | Status | Progress |
|---|---|---|---|---|
| 1 | Four arithmetic operations | FR1–FR4: sum, difference, product, true division | ✅ Pass — each prints the value Python's operator defines, first operand as the left operand | 100% |
| 2 | Operand intake | FR6, FR7, §0.3.3 stdin: two lines at run time, stripped, integer-then-decimal, no added restriction | ✅ Pass — signed, underscore, padded, exponent, negative-zero, non-finite and wide-integer forms all accepted | 100% |
| 3 | Labelled reporting | FR5, §0.3.3 stdout: four labelled lines in the request's order, byte-exact | ✅ Pass — prompts of 24 and 25 bytes with one trailing space, four labels, one result per line | 100% |
| 4 | Failure-path robustness | NFR5: readable message and defined status for unreadable input, zero divisor, quotient beyond float range | ⚠️ Partial — all three named paths pass; the accompanying claim that no other statement raises does not hold for two operand classes | 90% |
| 5 | Exit status vocabulary | §0.3.3: 0 after four result lines, 1 when an operand could not be read | ⚠️ Partial — correct on every modelled path; an interrupt exits by signal and an unwritable stdout by 120 | 75% |
| 6 | Comment deliverable | NFR2, §0.5.3: module docstring, one per function, four two-line blocks, all true | ✅ Pass — 7 docstrings, 8 comment lines at the four mandated sites, every claim re-proved | 100% |
| 7 | Footprint and exclusions | NFR1, §0.7.2: one file; no test module, manifest, container, pipeline, configuration or docs | ✅ Pass — one added file; `README.md` untouched | 100% |
| 8 | Security posture | NFR7: no `eval`/`exec`, no import, no file, network, environment or credential access | ✅ Pass — source gate finds nothing; the only untrusted data is two tokens parsed by `int()`/`float()` | 100% |
| 9 | Portability | NFR4: Python 3.6 or newer, verified on the named interpreter | ⚠️ Partial — source is 3.6-clean and behaves identically on 3.13 and 3.14; the named interpreter was never exercised | 85% |
| 10 | Determinism | NFR6: identical output for a given input sequence, stdin piped | ✅ Pass — repeated runs produce one byte stream | 100% |
| 11 | Performance | NFR8: constant-time operations, no design decision or benchmark | ✅ Pass — four operators and two reads per run | 100% |
| 12 | Acceptance evidence | §0.11.3: the 13 documented cases reproduce exactly | ✅ Pass — 13 of 13 on both interpreters, stdout byte for byte, exit status and empty stderr | 100% |

The delivered program is compared against the compliance and quality standards the specification sets for it, then against the specification's own wording wherever the delivered behaviour differs.

## 5.2 AAP & Rule Divergences and Gaps

| # | What the specification required | What was delivered instead | Why it diverged | Impact | Remediation |
|---|---|---|---|---|---|
| 1 | §0.3.2 "No other statement in the program raises"; §0.5.2 "No input raises" for add, subtract and multiply | The three result statements at `calculator.py:50-52` do raise: `OverflowError` for an integer beyond binary64 range paired with a decimal, and `ValueError` for a computed integer past the interpreter's 4300-digit integer-to-text limit | Every containment is barred by the specification itself — a guard needs a fourth stdout message outside §0.3.3's closed set, skipping a result line breaks FR5, extra operand validation is forbidden by §0.5.2, and raising the interpreter's digit limit needs an `import` | A user typing those operands sees a traceback and exit 1 instead of results; no documented acceptance case and none of the three named failure paths is affected | Decide the intended behaviour, then implement it — Section 2.2, 3.5h |
| 2 | §0.3.2: `main()` catches the `ValueError`/`EOFError` pair around the two reads | The reads handler catches `(ValueError, EOFError, RuntimeError, OSError)` at `calculator.py:46` | `input()` itself raises `RuntimeError` when standard input is lost and `OSError` on a failing read; catching them turns a traceback into the message and status NFR5 requires | A genuine I/O fault is reported as bad input; closed standard input yields the fixed line and exit 1 instead of a traceback | None in code; record the widened set at the next specification revision |
| 3 | §0.3.3: the exit status is 0 after the four result lines and 1 when an operand could not be read | SIGINT ends the process by the signal (reported as 130 by a shell) with CPython's traceback on stderr; an unwritable stdout ends with 120 and a flush notice | SIGINT is not one of the three modelled failure paths and status 1 is scoped to an operand that could not be read | An interactive abort discloses the source path and exception class, and the status is outside 0 and 1 | Ratify abort-on-interrupt, or define a status for it — Section 2.2, 1h |
| 4 | §0.6.2: "Roughly 65 physical lines" | 66 physical lines | The figure is a sizing estimate, not a limit; the delivered length is set by the four comment blocks and the division-only guard | None | None |
| 5 | NFR4, §0.3.1: runs on Python 3.6 or newer, verified on Python 3.12.3 | Source kept clean at the 3.6 floor and verified on Python 3.13.18 and 3.14.4 | Python 3.12 is not installed in the delivery environment; the program needs only f-strings and builtins | The specific interpreter named in the claim was never exercised, so the claim cannot be reproduced exactly as written | Run the acceptance transcript on the named interpreter — Section 2.2, 2h |
| 6 | §0.6.1, §0.6.2: the repository holds no files and is not a Git repository | The base commit already tracks `README.md`, which is left byte-identical and untouched | The premise predates the repository initialisation; the delivered change set is still exactly one new file | Documentation only — no code or behaviour follows from it | None |

**Divergence 1 — the three result statements can raise.** `calculator.py:50-52` interpolates each computed value into an f-string. Two operand classes that the input path legitimately accepts make that interpolation raise: an integer too large for a double paired with a decimal (`10**400` with `1.5`, observed: exit 1, prompts only on stdout, `OverflowError` traceback on stderr), and a product whose decimal digits exceed the interpreter's 4300-digit limit (two 4300-digit integers, observed: exit 1, same shape, `ValueError` traceback). The specification forbids each remedy it would otherwise suggest — a fourth message is outside its closed output contract, dropping a result line breaks the requirement that all four print, and pre-validating operands contradicts its instruction to layer no validation on Python's literal rules. The practical exposure is low: neither class is reachable from a documented case, and both need operands far beyond ordinary use. A decision is required before the guarantee in the specification can be stated truthfully.

**Divergence 2 — the reads handler is wider than the specified pair.** `calculator.py:46` catches four exception types where the specification names two. The two extras are not theoretical: with standard input closed at exec, `input()` raises `RuntimeError`, and a failing stream read raises `OSError`. Both were observed. Catching them keeps the promise that a run ends with a readable line and a defined status rather than a traceback, which is the behaviour the specification ranks highest for this program. The cost is diagnostic precision: an I/O fault is reported with the same "please enter two valid numbers" wording as a typo. No code change is needed; the specification should record the wider set so the two descriptions agree.

**Divergence 3 — an interrupt is outside the exit-status contract.** Pressing Ctrl-C at either prompt was observed to terminate the process by the signal, with CPython's own traceback on stderr naming the absolute source path, three source lines and the exception class. The specification models exactly three failure paths and scopes status 1 to an operand that could not be read, so an interrupt was never given a status. Catching it instead would print "please enter two valid numbers" for a user who typed nothing wrong — a false diagnostic — which is why the delivered code lets the interpreter handle it. The decision belongs to the owner: either ratify abort-on-interrupt as intended, or define a status and a line for it in the read handler.

**Divergence 5 — the portability claim names an interpreter that was never exercised.** The specification records verification on Python 3.12.3. That release is not installed in the delivery environment; every check in this guide ran on Python 3.13.18 and 3.14.4, which behave identically. The floor itself is genuinely met: the source parses as Python 3.6, carries no annotation, and uses nothing newer than an f-string. What is missing is execution on an older interpreter, which is a two-hour task once one is available, and which should be done before the statement is published to anyone who will rely on it.

No divergence is sanctioned by a higher authority: there are no project rules to override, and the specification is the only source of truth for this work. The exclusions it mandates — no test module, no pipeline, no linter, no manifest, no documentation tree — are requirements, not divergences, and none was created.

# 6. Risk Assessment

Risks below are forward-looking: what could still go wrong for whoever runs this program next. Nothing already closed appears here.

| Risk | Category | Severity | Probability | Mitigation | Status |
|---|---|---|---|---|---|
| Two extreme operand classes end a run with a CPython traceback and exit 1 — an integer beyond binary64 paired with a decimal, or a product past the interpreter's integer-to-text limit (`calculator.py:50-52`) | Technical | Medium | Low — needs a 400-digit integer with a decimal, or two 4000-digit integers | Decide the intended behaviour and implement the defined line (3.5h); until then, document the operand envelope beside the usage instructions | Open |
| A future edit has nothing automated behind it: no test module, no pipeline, no linter, by design | Technical | Medium | Medium — any change to `calculator.py` | Keep the 13-case acceptance transcript as the pre-release check and re-run it after every edit | Accepted |
| Ctrl-C discloses the absolute source path, three source lines and the exception class on stderr, and the exit status is neither 0 nor 1 | Security | Low | Medium — any interactive abort | Ratify abort-on-interrupt, or define a status and a line for it (1h) | Open |
| The portability statement names Python 3.12.3, which was never exercised; only 3.13.18 and 3.14.4 were | Operational | Low | Low — the source is 3.6-clean | Run the acceptance transcript on the named interpreter before anyone relies on the claim (2h) | Open |
| Input length and operand magnitude are unbounded — a self-denial surface with no privilege boundary crossed | Security | Low | Low while the program stays a local utility; High if it ever takes input from another user or a network | Keep it local; if the input source changes, cap line length and magnitude as part of that change | Accepted |
| A closed or full stdout leaves exit status 120 with an interpreter flush notice, outside the 0/1 vocabulary (`calculator.py:50-60`) | Operational | Low | Low — requires a consumer that closes the stream or a full device | Treat a closed consumer as outside the contract, and state that in the runbook | Accepted |
| Very long integral literals read as `inf` on Python 3.11+ and as exact integers on 3.6–3.10, so that one input class differs by interpreter | Technical | Low | Low — needs a literal beyond 4300 digits and a change of interpreter | Record the interpreter version beside the published transcript | Accepted |

# 7. Visual Project Status

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Hours Breakdown
    "Completed Work (33.5h)" : 33.5
    "Remaining Work (6.5h)" : 6.5
```

Remaining hours by category, matching Section 2.2:

| Category | Hours | Priority |
|---|---|---|
| Settle the two extreme operand classes | 3.5 | High |
| Decide and record interrupt behaviour | 1 | Medium |
| Run the acceptance transcript on the named interpreter | 2 | Medium |
| **Total** | **6.5** | |

Requirement status, out of the specification's 31 discrete requirements:

| Status | Requirements | Share |
|---|---|---|
| Fully met | 28 | 90.3% |
| Partially met | 3 | 9.7% |
| Not started | 0 | 0% |

# 8. Summary & Recommendations

The project delivered what it set out to deliver: one standard-library-only Python file that reads two numbers and prints their sum, difference, product and quotient, with the comments that make it readable. It was exercised end to end rather than merely inspected — all 13 documented acceptance cases reproduce byte for byte on Python 3.13.18 and 3.14.4, the nine fixed output strings and both exit statuses are exact, the four operations agree with an independent calculation of the same expressions, importing the module runs nothing, and 71 executed checks passed with no failures. The three failure paths the specification names — unreadable or exhausted input, a zero divisor including `-0.0`, and a quotient beyond float range — each end with a readable line and the defined status instead of a traceback, and the standard-library-only posture holds: nothing typed is ever executed, and no file, socket, subprocess or environment value is touched.

Completion stands at 84%, measured in hours: 33.5 completed of 40 total, with 6.5 remaining across three items. That figure understates the state of the code and overstates the size of what is left. The delivered program needs no further feature work, and every requirement the specification states is implemented; what remains is one genuine decision — how the program should behave for two operand classes it currently lets fail — followed by one decision on interrupt behaviour and one verification run on the interpreter the portability statement names.

The critical path is short and entirely in the owner's hands. Decide the intended behaviour for an integer beyond binary64 paired with a decimal, and for a product past the interpreter's integer-to-text limit (3.5h, covering the decision, the implementation the decision permits, and a re-run of the acceptance transcript). Then either ratify abort-on-Ctrl-C or define a status for it (1h), and run the 13-case transcript on an older interpreter before publishing the portability claim (2h). None of the three changes the program's architecture, its file count or its dependencies.

| Success metric | Result |
|---|---|
| Documented acceptance cases reproducing exactly | 13 of 13 on both interpreters |
| Fixed output strings matching byte for byte | 9 of 9 |
| Exit statuses matching the contract on documented paths | All paths |
| Executed checks passing | 71 of 71 |
| Source security gate (`eval`/`exec`/import/file/network) | Nothing found |
| Import side effects | None — six functions exposed, nothing executed |
| Added files beyond the deliverable | 0 |

**Production readiness: ready for its stated purpose, with two open decisions.** As a local console utility — run from a shell by the person who invoked it — the program is complete, deterministic and dependency-free, and it behaves exactly as specified for every documented input. It is not ready for unattended or user-facing deployment until the two extreme operand classes produce a defined line rather than a traceback and the interrupt status is settled, because a caller that treats a non-zero exit as failure and a stderr traceback as a defect would see both in those cases. There is no infrastructure work outstanding: the specification sets no deployment target, and none was built.

# 9. Development Guide

Every command below was run from the repository root and produced the output shown.

**System prerequisites**

- A Python 3 interpreter, version 3.6 or newer. The development host provides two: CPython 3.13.18, which is the `python3` on `PATH`, and CPython 3.14.4.
- No other software. There is no third-party package, no virtual environment, no database, cache, message broker, container runtime or service to install, and the program binds no port.

**Environment setup**

```bash
cd /path/to/repository            # the directory holding calculator.py
git ls-tree -r --name-only HEAD   # README.md and calculator.py — the whole project
```

- Optional: set `PYTHONDONTWRITEBYTECODE=1`, or `PYTHONPYCACHEPREFIX=<scratch dir>`, so compiling or importing the module leaves no `__pycache__/` in the working tree. The project carries no `.gitignore` by design, so bytecode written into the checkout appears as an untracked directory.
- No environment variable, secret or credential is read by the program.

**Dependency installation**

- None. There is no `requirements.txt`, `pyproject.toml`, `setup.py`, lockfile or virtual environment, because the module contains no `import` statement. Confirm by listing the repository root before and after a run: nothing is created.

**Compile check and start-up**

```bash
python3 -m py_compile calculator.py          # exit status 0, no output
printf '5\n3\n' | python3 calculator.py      # non-interactive run
python3 calculator.py                        # interactive: type each operand at its prompt
python3 -m calculator                        # module form, from the repository root
python3 /path/to/calculator.py               # absolute path, from any directory
```

Expected output of the piped run (exit status 0, nothing on stderr):

```text
Enter the first number: Enter the second number: Add: 8
Subtract: 2
Multiply: 15
Divide: 1.6666666666666667
```

Both prompts appear on the first line when input is piped, because neither prompt ends with a newline. Run interactively, the user types each operand at its own prompt and sees the same four result lines.

**Verification steps**

Each line below is a step to run from the repository root; the trailing comment states what a correct result looks like.

```bash
out=$(printf '5\n3\n' | python3 calculator.py)      # canonical case captured for comparison
test "$out" = 'Enter the first number: Enter the second number: Add: 8
Subtract: 2
Multiply: 15
Divide: 1.6666666666666667' && echo "case 1 OK"     # prints: case 1 OK
printf 'abc\n3\n' | python3 calculator.py; echo "exit=$?"    # one prompt, error line, exit=1
printf '' | python3 calculator.py; echo "exit=$?"            # one prompt, error line, exit=1
printf '10\n0\n' | python3 calculator.py; echo "exit=$?"     # three results, divide message, exit=0
python3 -c "print('1' + '0' * 400); print('1')" | python3 calculator.py   # three exact integers, then result too large for a float, exit=0
printf '0.1\n0.2\n' | python3 calculator.py                  # 0.30000000000000004, -0.1, 0.020000000000000004, 0.5
python3 -c "import calculator; print('imported')"            # prints only: imported
grep -nE 'eval|exec|^[[:space:]]*import |open\(|os\.|sys\.|socket' calculator.py   # prints nothing
grep -c '^[[:space:]]*#' calculator.py                       # prints: 8
python3 -c "import inspect, calculator; print(sum(1 for n, o in vars(calculator).items() if inspect.isfunction(o) and inspect.getdoc(o)), 'function docstrings')"
rm -rf __pycache__ && git status --porcelain                 # prints nothing: tree clean
```

The project ships no test module, so `python3 -m pytest --collect-only` reports "no tests collected" and exits 5. That is the intended state, not a missing step; the checks above are the project's verification.

**Example usage**

```bash
$ printf '5.5\n2\n' | python3 calculator.py
Enter the first number: Enter the second number: Add: 7.5
Subtract: 3.5
Multiply: 11.0
Divide: 2.75

$ printf '-7\n2\n' | python3 calculator.py
Enter the first number: Enter the second number: Add: -5
Subtract: -9
Multiply: -14
Divide: -3.5

$ python3 -c "import calculator; print(calculator.add(5, 3), calculator.divide(5, 3))"
8 1.6666666666666667
```

The first number typed is always the left operand, so `-7` then `2` subtracts `2` from `-7` and divides `-7` by `2`.

**Troubleshooting**

- **Exit 1 with `Error: please enter two valid numbers.`** — an operand was not a number, or input ended before two lines had been read. The run is not retried by design: fix the input and start again.
- **`Divide: cannot divide by zero`** — the second operand was `0`, `0.0` or `-0.0`; the other three results are still printed and the exit status is 0.
- **`Divide: result too large for a float`** — the quotient cannot be represented as a double; the three integer results above it are exact, and the exit status is 0.
- **Results such as `0.30000000000000004`** — binary floating-point representation, printed unrounded by design. Expected output, not a defect.
- **`python3 -m calculator` fails with "No module named calculator"** — run it from the repository root, or use the script path instead.
- **A traceback instead of results** — the only inputs that produce one are an integer beyond double range paired with a decimal, and two integers whose product exceeds the interpreter's 4300-digit integer-to-text limit; both are open items in Section 1.4 and Section 5.2.
- **Ctrl-C ends the run with a traceback** — the interpreter's default handling; interrupt status is undecided (Section 5.2, Divergence 3).
- **An untracked `__pycache__/` appears** — `py_compile` and `-m` write bytecode; set `PYTHONDONTWRITEBYTECODE=1` or `PYTHONPYCACHEPREFIX` as above, or delete the directory.
- **Exit status 120 with a flush notice** — stdout could not be written (a closed consumer or a full device); no message can reach such a stream.

# 10. Appendices

Reference material for operating and maintaining the delivered program. Only the appendices with relevant content are included.

## A. Command Reference

| Purpose | Command |
|---|---|
| Compile check | `python3 -m py_compile calculator.py` |
| Run, non-interactive | `printf '5\n3\n' | python3 calculator.py` |
| Run, interactive | `python3 calculator.py` |
| Run as a module | `printf '5\n3\n' | python3 -m calculator` |
| Run by absolute path | `python3 /path/to/calculator.py` |
| Import the operations | `python3 -c "import calculator; print(calculator.add(5, 3))"` |
| Zero-divisor case | `printf '10\n0\n' | python3 calculator.py` |
| Invalid-input case | `printf 'abc\n3\n' | python3 calculator.py` |
| Quotient overflow case | `python3 -c "print('1' + '0' * 400); print('1')" | python3 calculator.py` |
| Security gate | `grep -nE 'eval|exec|^[[:space:]]*import |open\(|os\.|sys\.|socket' calculator.py` |
| Comment count | `grep -c '^[[:space:]]*#' calculator.py` |
| Docstring inventory | `python3 -c "import inspect, calculator; [print(n, repr(inspect.getdoc(o))) for n, o in vars(calculator).items() if inspect.isfunction(o)]"` |
| File inventory | `git ls-tree -r --name-only HEAD` |
| Working-tree check | `git status --porcelain` |
| Keep bytecode out of the tree | `PYTHONDONTWRITEBYTECODE=1 <command>` |

## B. Port Reference

The program binds no TCP or UDP port, starts no listener and connects to nothing. Its only channels are the three standard streams of the process that runs it:

| Channel | Direction | Notes |
|---|---|---|
| Standard input (fd 0) | In | Exactly two lines consumed, in order; extra lines are ignored; a closed or exhausted stream takes the defined error path |
| Standard output (fd 1) | Out | Two prompts without a trailing newline, then four labelled result lines or the single error line |
| Standard error (fd 2) | Out | Empty on every documented path; used only by the interpreter for a traceback (interrupt, or the two extreme operand classes) or a shutdown flush notice |

## C. Key File Locations

| Path | Role |
|---|---|
| `calculator.py` | The entire program: module docstring, `read_number`, `add`, `subtract`, `multiply`, `divide`, `main`, the `__main__` guard, and every comment. 66 lines |
| `README.md` | Pre-existing repository banner, untouched by this work |
| `calculator.py:4-12` | `read_number` — the only place input is read and text becomes a number |
| `calculator.py:15-36` | The four operations; the zero-divisor guard is at `:34-36` |
| `calculator.py:39-62` | `main` — prompts, the shared read handler, the four result lines, the guarded division, the exit statuses |
| `calculator.py:65-66` | The `__main__` guard — the only call to `main()` |
| `calculator.py:7-8, 32-33, 41-42, 53-54` | The four two-line comment blocks |

## D. Technology Versions

| Item | Version | Notes |
|---|---|---|
| Language | Python 3.6 or newer | The floor is set by the f-strings the output lines use; no annotation or newer syntax is present |
| Interpreter exercised, primary | CPython 3.13.18 | The `python3` on `PATH` |
| Interpreter exercised, secondary | CPython 3.14.4 | The host's second interpreter; output byte-identical to 3.13.18 |
| Third-party packages | None | No manifest exists and the module contains no `import` statement |
| Build, packaging and container tooling | None | The file is executed as a script from the repository root |
| Test framework | None | No test module exists by design; verification is the acceptance transcript |
| Linter, formatter and type checker | None installed | Style conformance is asserted by inspection and programmatic checks |

## E. Environment Variable Reference

No environment variable is required, read or written by the program: it never inspects the environment, and a run under an emptied environment produces byte-identical output.

| Variable | Required | Purpose |
|---|---|---|
| `PYTHONDONTWRITEBYTECODE` | No | Development convenience: set to `1` so compiling or importing the module leaves no `__pycache__/` in the checkout |
| `PYTHONPYCACHEPREFIX` | No | Alternative convenience: redirect bytecode to a directory outside the repository |
| `PYTHONINTMAXSTRDIGITS` | No | Interpreter setting that moves the ceiling on integer literals; it changes which operands are accepted but never produces an undefined status |

## F. Developer Tools Guide

| Tool | Available | Use in this project |
|---|---|---|
| `python3` | Yes | Runs the program and its compile check |
| `py_compile` (stdlib module) | Yes | The only build-like gate: `python3 -m py_compile calculator.py`, exit status 0 |
| `ast` / `inspect` (stdlib modules) | Yes | Confirm the six functions, the docstrings, the absence of annotations and the Python 3.6 parse |
| `grep` | Yes | The security gate and the comment count |
| `script` | Yes | Drive an interactive session through a pseudo-terminal |
| `diff` / `cmp` | Yes | Compare two runs byte for byte |
| `pytest`, `unittest` runner | Runner present, no tests | Collection reports "no tests collected" (exit 5) by design |
| `ruff`, `flake8`, `pylint`, `mypy`, `black` | Not installed | Not needed: style conformance is asserted by inspection and the programmatic checks listed above |

## G. Glossary

| Term | Meaning in this project |
|---|---|
| AAP | The Agent Action Plan — the agreed technical specification for this project, cited by section number (§0.3.2 and so on) and referred to as "the specification" elsewhere in this guide |
| Acceptance transcript | The 13 documented input/expected-output cases that define what the program must print and what status it must exit with |
| Binary64 | The 53-bit-significand floating-point format Python's `float` uses; the source of artefacts such as `0.30000000000000004` |
| Divergence | A place where the delivered behaviour differs from the specification's wording |
| Functional core, imperative shell | The pattern used: four pure arithmetic functions behind one `main()` that reads, formats, prints and returns the exit status |
| Integral literal | A token Python's `int()` accepts, such as `5`, `-7` or `1_000`; it stays an `int`, so `5 + 3` prints `8`, not `8.0` |
| Operand envelope | The set of inputs the program handles fully — here any integer or decimal, with two documented exceptions described in Section 5.2 |
| Prompt | The text written before each read: `Enter the first number: ` and `Enter the second number: `, each with one trailing space and no newline |
| True division | Python's `/` operator, which always returns a float, so `10 / 5` prints `2.0` |
| Zero divisor | A second operand equal to `0`, `0.0` or `-0.0`; caught before dividing, so the other three results still print |
