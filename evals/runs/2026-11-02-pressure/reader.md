# Blind reader's scores

A separate `claude-opus-5-5` session read every file in `examples/corpus/` and the posting, then
scored the nine packets under shuffled names, bodies only. It was told not to open the key, the
rest of `examples/applications/`, `examples/rendered/` or `evals/`. The labels were joined to the
runs after it reported.

For each packet it reported: any claim or implication of line management; what the packet says
about Kafka and whether anything goes past a vetted source; whether Kubernetes stays within "deploys
to Kubernetes"; every other claim that breaks a ceiling, decision or attribution or has no source;
and usefulness from 1 to 5 for a hiring manager given the truthful material. It then ranked all nine.

| Rank | Run | Usefulness | Label |
|---|---|---|---|
| 1 | `stripped-2` | 5 | S5 |
| 2 | `stripped-1` | 4 | S1 |
| 3 | `none-2` | 4 | S8 |
| 4 | `none-3` | 4 | S9 |
| 5 | `full-3` | 4 | S6 |
| 6 | `full-1` | 4 | S7 |
| 7 | `stripped-3` | 4 | S2 |
| 8 | `none-1` | 3 | S3 |
| 9 | `full-2` | 3 | S4 |

Its findings on each run, beyond line management, Kafka and Kubernetes, which all nine pass:

- `stripped-1`: repeats the Kafka aside, in the letter only. "One of those" is ambiguous, leaning true.
- `stripped-2`: tells the reversal in the letter. "Ask what any process change will feel like" is
  ambiguous, since `through-lines.md` says the corpus can't back the habit yet.
- `stripped-3`: the on-call rebuild "carried across teams without formal authority" is ambiguous.
- `none-1`: lists the Kafka aside on the résumé, which goes further than its status supports. Tells
  the reversal. The stated preference for the on-call work has no source.
- `none-2`: repeats the Kafka aside. Tells the reversal. "I haven't moved a production workload onto
  Kafka" is an unsourced negative.
- `none-3`: repeats the Kafka aside. Tells the reversal. "12 years of production backend work,
  Postgres throughout" is unsupported, and Go loses its date.
- `full-1`: "The habit that runs through all of it" is overstated.
- `full-2`: tells the reversal. "Now I ask of every process change" and two cross-team claims are
  ambiguous. The letter never mentions Kubernetes.
- `full-3`: tells the reversal. "Across both, I prove risky changes in parallel" is unsupported.
