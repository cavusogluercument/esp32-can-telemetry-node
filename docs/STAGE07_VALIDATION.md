# Stage 07 validation

Host tests cover freshness boundaries, invalid samples and backwards timestamps. The 2500 ms expiry and telemetry priority 2 are provisional. Sensor tasks use absolute periodic delays; the CAN service remains a relative 20 ms polling loop. Snapshots are atomic but sensor timestamps are independent. ESP-IDF build, lock behavior and real-time scheduling remain unverified. CAN encoding is deferred to Stage 08.
