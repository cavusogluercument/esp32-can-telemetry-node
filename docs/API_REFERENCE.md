# Host API reference

| Interface | Contract |
|---|---|
| `software.can_decoder.decoder.decode(frame_id, data)` | Decode an integer standard CAN ID and eight payload bytes into a dictionary; invalid measurement groups become None. |
| `software.can_decoder.decoder.parse_line(line)` | Parse compact CAN text, optionally with candump timestamp/interface; reject unsupported frame types. |
| `software.can_simulator.frames(cycle, scenario='normal')` | Return synthetic Frame objects; bus_off returns an empty tuple. |
| `Frame.line()` | Return uppercase ID#payload text. |
| `software.dashboard.snapshot(cycle, scenario='normal')` | Return cycle, scenario, messages and state. Each message includes raw frame text. |
| `software.data_logger.rows(cycles, scenario, fault_start, fault_length, session_id)` | Yield one dictionary per nominal cycle; 1–100000 cycles. Optional arguments have defaults. |
| `software.data_logger.export(path, cycles, scenario, fault_start, fault_length)` | Create a new UTF-8 CSV and return session ID; existing files are rejected. |

## HTTP interface

The server binds to 127.0.0.1 only. GET `/` serves the dashboard; GET `/api/sample?cycle=0&scenario=normal` returns JSON. Cycle range is 0–1000000000. Defaults are zero and normal. Invalid parameters return HTTP 400 with an error object; unknown paths return 404. Responses are not cached. No authentication or remote deployment support is provided.

Scenarios: `normal`, `sensor_fault`, `adc_fault`, `bus_off`, `task_fault`. Bus-off returns an empty messages array and state `NO DATA`. The endpoint is stateless and accepts `bus_off_count` (0–254, default 0). The browser supplies its session count; CLI and CSV track their fault window.

## CSV schema

`session_id,source,cycle,elapsed_ms,scenario,state,frame_count,temperature_c,humidity_pct,pressure_pa,voltage_mv,raw,faults,confirmed_tx,tx_failed,rx_count,bus_off_count,environment_frame,analog_frame,heartbeat_frame,diagnostics_frame`

Elapsed time is nominal simulation time. Source is simulation. Unavailable values are blank. Browser export is a separate displayed-session format. See [wire protocol](../protocol/CAN_PROTOCOL.md) for units and sentinels.
