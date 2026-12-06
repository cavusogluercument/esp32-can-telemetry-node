# Software

Host tools include a decoder, simulator, local dashboard and CSV logger. See [user guide](../docs/USER_GUIDE.md) and [API reference](../docs/API_REFERENCE.md).

## Stage 10 decoder

Python 3.9+; standard library only. From the repository root run
`python -m software.can_decoder 100#FF9C1388018BCD01`.
Without arguments, reads compact candump lines from stdin and emits JSON Lines.
Invalid measurement groups and unavailable counters become JSON null. Unknown IDs,
malformed frames, extended IDs, RTR and CAN FD are rejected; errors go to stderr
and cause exit status 1. The decoder implements the existing DBC layout manually;
external DBC parser parity and live CAN input remain unverified.
