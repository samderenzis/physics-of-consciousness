# The first run's own files

Unchanged copies, kept as a record. The programs expect the tables of draws, which aren't passed on. `analyse.py` is the same file as `code/first_analysis.py`.

| File | What it is |
|---|---|
| `run_france.txt` | the planned French run |
| `simulate.py`, `simulated_check.txt` | made-up draws that tested the method before real ones were opened |
| `extras.py`, `run_extras.txt`, `simulated_check_extras.txt` | everything thought of afterwards, the Powerball draws, and an older French record |

**A mismatch in the log.** `simulate.py` was saved again 22 seconds after its fingerprint was taken, so it doesn't match the one in `first-run-LOCK.txt`. What changed wasn't written down. It was before any real draw was opened, and the program only makes up draws. Run again, it prints exactly what `simulated_check.txt` holds. The plan and the analysis program do match their fingerprints.

The log also names files from the study's working folders that aren't here, among them the tables of draws.
