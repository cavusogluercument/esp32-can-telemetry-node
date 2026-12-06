# Stage 17 — CI configuration

The workflow triggers on push, pull request and manual dispatch. Read-only repository permissions are used. Host tests run on Ubuntu with Python 3.9 and 3.12; explicit Bash enables pipefail so tee does not mask failures. A separate job uses the ESP-IDF v5.4.2 Docker image to set the ESP32 target and build. Logs are retained even on failure; firmware outputs are uploaded after successful build.

Local validation: 39 unittest tests passed; workflow YAML parsed with PyYAML BaseLoader and trigger/job keys checked. See STAGE17_TEST_OUTPUT.txt. The two new tests check configuration text and build inputs, not GitHub Actions semantics.

Pending: remote workflow execution, Docker image availability, target compilation, actionlint, hardware and browser validation. Docker and ESP-IDF are not installed in the local validation environment. Action major tags and Docker version tag are not immutable digest pins. No repository changes were pushed. The prior simulator history inconsistency remains open.
