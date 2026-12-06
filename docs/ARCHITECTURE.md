# System architecture

```mermaid
flowchart LR
 B[BME280] -->|I2C| S[Sensor manager]
 A[Analog input] -->|ADC| S
 S --> T[Telemetry encoder]
 D[Diagnostics] --> T
 T --> C[TWAI driver]
 C --> X[CAN transceiver]
 X --> N[Bench CAN network]
 N --> H[Host CAN adapter]
 H --> P[Python decoder]
 M[Simulator] --> P
 P --> L[CSV logger]
 P --> G[Dashboard]
```

## Firmware boundaries
Sensor manager owns sampling and validity. Telemetry encoder is independent of hardware and uses explicit byte order. CAN driver owns transmit and recovery. Diagnostics uses synchronized counters and distinguishes queued messages from confirmed transmissions. A periodic task publishes snapshots without blocking indefinitely. Host software must distinguish simulated and physical data.

## Hardware boundaries
A regulated 3.3 V supply powers the ESP32 and transceiver. Use termination only at bus endpoints. Input protection, ADC range, source impedance, grounding, regulator sizing and EMC remain engineering review items.
