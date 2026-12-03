# How the two Giuga certificate parameters were selected

The parameter search first compared simpler relaxations of the prime incompatibility graph. The prime-bound calculation ultimately used separate penalties for changes and for omissions. The decimal-size calculation used a binary logarithmic budget and a smaller reference set. Both choices were then verified from scratch by the five-branch integer certificate one directory above. The search scores below are guides to choosing parameters. Only a successful whole-support rectangle check together with all five graph branches yields the paper's claimed exclusion.

All pilot programs and the driver in this directory were written for this work. Their only problem data are the displayed integers. Every program regenerates the primes, edges and reference set. To reproduce the two successful parameter choices and five unsuccessful choices, run from this directory with Python 3 and its standard library:

```sh
python3 scan.py selected > trial_output.txt
diff -u expected/selected.txt trial_output.txt
```

This entry point imports the delivered giuga_bounds.py from its parent directory. The TSV file parameter_trials.tsv gives every scalar input, including the numerators and denominators of the two perturbations. “Rectangle inconclusive” means that these parameters failed the final sufficient test. It says nothing about existence at that size. The last two columns give the certified change count and omission count when the test succeeds. The base contains 11,546 primes at the prime cutoff, and 7,991 at the reference cutoff for the decimal calculation.

The original search programs appear in searches/. Each input row in search_inputs.tsv is one invocation, and concatenated stdout for that group appears in expected/GROUP.txt. The first positional argument is always the exclusive prime cutoff except for the tune program, whose grid is built in. The extra arguments of the decimal programs are the decimal exponent and exclusive reference cutoff. To replay a group's complete history, use its group name in the following command. Use `python3 scan.py --help` for all names and `python3 scan.py all` for the combined run.

```sh
python3 scan.py primeflow2 > primeflow2_output.txt
diff -u expected/primeflow2.txt primeflow2_output.txt
```

| Groups | Implementation | Purpose and limitations |
|---|---|---|
| forest-strategies | test.py | Compare the least parent, greatest parent and largest residual-weight parent when keeping only one edge toward each smaller prime. The output gives relaxed reciprocal totals. Its original stdout was transient, so the included output is a replay at 321289. |
| range | newbound.py | Try a dual slack with a forced subcollection of the greedy reference primes. Small moduli made this early lattice test unproductive far beyond the old bound. The code predates the general nonnegative truncation of modified weights. |
| forest, opt, opt2 | forest.py, opt.py | Keep the least-integer parent, compute a forest dynamic program, and scan a penalty for changing membership of the reference set. The two scripts use different integer grids for the penalty. The first whole-support Euclidean trials appear here. |
| digits, digits2 | digits.py | Add the integer binary logarithmic weight and possible prime tail to the forest relaxation. Vary the decimal target and the cutoff of the greedy reference set. The printed spare bits are a coarse size estimate. |
| digitflow, digitflow2 | digitflow.py | Replace the critical forest relaxation by the bipartite flow for the branch with fixed primes 5, 7, 13. Test reference 315000 and several decimal sizes. These runs first identified a region around the final 43750 threshold. |
| primeflow | primeflow.py | Scan a single change penalty using the full incompatibility graph. The score approximates the bit headroom using the cutoff for every missing prime. |
| primeflow2 | primeflow2.py | Scan movement and omission penalties separately. The resulting score suggested using the actual product of the largest possible omitted reference primes for the final rectangle. |
| tune | tune.py | With target 44000, solve a finite linear relaxation on a grid of graph cutoffs, reference cutoffs and penalties. It uses floating-point logarithms and the SciPy HiGHS solver. This pilot alone needs NumPy and SciPy. The run used NumPy 2.3.5 and SciPy 1.17.0. Changes in an optimizer's tolerances can change a rounded pilot score. |
| selected | scan.py calling giuga_bounds.py | Replay the exact five-branch checks on both successful parameters, plus the 44000 trials that failed the rectangle test. The checked integers and separate verification programs one directory above supply the publication evidence. |

The downloaded comparison papers, third-party implementations and certificates, and editorial scripts which fetched sources or generated prose are outside these computations. No external graph file, optimizer, or downloaded certificate enters either exact numerical result.

On 2 December 2026, the 45 invocations listed in search_inputs.tsv ran again in this layout. All eleven groups with an existing discovery transcript reproduced it byte for byte. The twelfth group, the initial three-forest comparison, produced its archived replay output. The seven exact trials completed using the delivered verifier and produced expected/selected.txt.
