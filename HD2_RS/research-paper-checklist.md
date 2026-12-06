# Research Paper Checklist: Python vs C Performance Gap

## Topic

How does the performance gap between Python and C change as input size grows, and how does it differ across algorithm types (sorting, searching, recursion)?

Type of study: computational experiment. No human participants.

## Sub-questions

- Is the gap a constant factor, or does it change with input size n?
- Which algorithm is most affected by Python's interpretation overhead, and why?
- How much does the C compiler optimisation level (-O0 vs -O2) change the gap?

## Phase 1: Confirm and plan

- [ ] Send the convenor a short summary: research question, chosen algorithms, measurement method. Get the topic confirmed before starting.
- [ ] Choose 3 to 5 algorithms in total, for example:
  - Sorting: Bubble Sort (O(n^2)), Merge Sort (O(n log n))
  - Searching: Linear Search, Binary Search
  - Recursion: recursive Fibonacci
- [ ] Choose input sizes that grow geometrically (for example doubling or multiplying by ten), so a log-log plot is meaningful.
- [ ] Check feasibility: for each algorithm, find the largest n that still lets you repeat the run about 30 times in Python.
- [ ] Decide input data types: random, already sorted, reversed.

## Phase 2: Design the method

- [ ] Fix the environment and record it: machine, CPU, RAM, OS, Python version, C compiler and version, compile flags.
- [ ] Use a fixed random seed so Python and C receive identical input data.
- [ ] Implement the same algorithm with the same logic in both languages. Do not compare a hand-written version against a built-in function, unless that is a deliberate extra experiment.
- [ ] Time only the algorithm itself. Exclude data generation, file reading, and printing.
- [ ] Pick a suitable clock in each language and note its resolution.
- [ ] For very fast runs (small n, Binary Search), repeat inside the timed section and divide, to reduce noise.
- [ ] Run each configuration about 30 times. Discard or clearly handle the first warm-up run.
- [ ] Close heavy background programs while measuring.
- [ ] Verify correctness: both implementations must produce the same, correct output before any timing is trusted.
- [ ] Write the method so another person could repeat it exactly.

## Phase 3: Collect data

- [ ] Save raw results to files (for example CSV): language, algorithm, n, data type, run number, time.
- [ ] Keep raw data separate from processed data.
- [ ] Compute mean and standard deviation per configuration.
- [ ] Compute the ratio Python time / C time for each configuration.

## Phase 4: Analyse and visualise

- [ ] Plot time vs n on log-log axes, one line per language, one plot per algorithm.
- [ ] Plot the Python/C ratio vs n for each algorithm.
- [ ] Include error bars or state the standard deviation.
- [ ] Prefer figures over tables in the Results section.
- [ ] Compare measured growth against the theoretical Big-O of each algorithm.

## Phase 5: Find sources (primary sources required)

- [ ] Official documentation on how CPython executes code (interpreter, bytecode).
- [ ] Official documentation on compiler optimisation levels (for example GCC).
- [ ] A textbook source on algorithm complexity (for example Cormen et al.).
- [ ] At least one academic paper that compares programming language performance.
- [ ] Read each source yourself before citing it. Cite consistently in the required referencing style.

## Phase 6: Write the paper

Structure:

1. Introduction
   - Background and why the question matters
   - Research question and sub-questions
   - Brief outline of the approach
2. Method
   - Environment, algorithms, input sizes, data types
   - Measurement procedure, number of repetitions, controls
   - Anything that limits fairness or repeatability
3. Results
   - Figures and key numbers only
   - No explanation here, just what was observed
4. Discussion
   - Explain why the gap behaves as observed (interpreted vs compiled, dynamic typing, function call overhead, memory management)
   - Link findings to Big-O and to the algorithm differences
   - Limitations (one machine, one compiler version, implementation choices)
   - Possible further work
5. Conclusion
   - Direct answer to the research question
6. References

## Phase 7: Final checks

- [ ] Every claim in Discussion is supported by your data or a cited source.
- [ ] Every figure has a caption, labelled axes, and units.
- [ ] Method contains enough detail to repeat the experiment.
- [ ] Code and raw data are saved and organised in case they are requested.
- [ ] The code is entirely your own work, and any sources of ideas are cited.
- [ ] Proofread for clarity and consistent terminology.
- [ ] Submit before the deadline in the unit schedule.

## Common pitfalls

- Timing includes input generation or printing.
- Too few repetitions, so results are noise.
- Different logic in the Python and C versions.
- Choosing n values that are too small for C to measure reliably.
- Describing results in the Results section instead of saving explanation for Discussion.
- Conclusions that go beyond what the data shows.
