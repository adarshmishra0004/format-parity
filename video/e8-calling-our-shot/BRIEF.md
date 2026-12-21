# BRIEF — E8 "Calling our shot"

**Series:** Terms made simple, Episode 8 (the plan doc's term table, row E8), the last term. Rebuilt in the kit on
2026-12-11 from the Claude Duet draft, with the fixes in `../duet-films-review.md`.
**The one idea:** the rules were frozen before the data, every run is sealed as it happens, and one command checks it
all afterwards.
**Everyday comparison:** sealing your prediction in an envelope, dated, before the match.
**Key picture:** Before / During / After (held, scene 6): the sealed plan, the chained receipts, the verify command.
**Audience:** anyone who watched E1 to E7. New words: pre-registration, hash chain (as "receipts"), formatparity verify.
**Truth:** every fact is in `claims-register.csv`:
- frozen at git tag `prereg-v1` (commit ab167d4, 5 December 2026), before any main-run data; the tag and the document
  are on the public GitHub repository (PREREGISTRATION status line);
- later changes are dated entries in the deviations log (§8) that say what changed, why, and whether it came before or
  after main-run data; the three entries shown are the real ones of 5, 6 and 7 December 2026;
- each run's trace is hash-chained and its last hash goes into run.json and the ledger (`verify.py`, check 2);
- `formatparity verify` runs five checks; the terminal shows their real names, as printed when every check passes.
**Not said:** that the ledger or the newer log entries are public (LEDGER.md is not yet in the repository, and the 6
and 7 December entries are not yet pushed); that verify re-hashes the model files (only with `--deep`).
**Examples, labelled on screen:** the envelope and its date, the receipt fingerprints, and the terminal.
**Hands over to:** the results, once they are in.
