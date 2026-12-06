# Telemetry sample store

Single-writer per sensor, atomic snapshot under a short critical section. Failed readings invalidate the channel immediately; successful readings expire after 2500 ms. No CAN serialization yet.
