# Release guide

Candidate: v2.0.0-rc.1. Publish as a prerelease, not a production release.

Clone the existing repository into a fresh directory. Create a branch from its default branch. Back up the original working tree. Replace tracked project contents with the extracted candidate, retaining `.git` and any original license or attribution obligations. Review `git status` and `git diff --cached` before committing. Push the branch and open a pull request. Do not force push or rewrite history. Require successful remote CI before merging. Tag the merged commit only after review.

Run `python -m unittest discover -s tests -v` on Linux/WSL with GCC. Run ESP-IDF 5.4.2 target compilation and inspect build logs. Complete the outstanding bench checks in [verification plan](VERIFICATION.md) before claiming hardware validation. Do not connect directly to vehicle power or networks.
