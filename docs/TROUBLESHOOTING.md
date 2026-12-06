# Troubleshooting

| Symptom | Action |
|---|---|
| Python module not found | Run from the repository root with Python 3.9+. |
| Dashboard port occupied | Run `python -m software.dashboard --port 8080` and open the matching local URL. |
| Decoder rejects input | Use a supported standard ID and exactly eight payload bytes; RTR, FD and extended frames are unsupported. |
| Empty measurement cells | Check scenario and validity flags; missing values are intentional, not zero. |
| No messages during bus-off | Expected simulator behavior; use a finite fault window to observe recovery. |
| CSV already exists | Choose a new filename; the logger refuses overwrite. |
| Different bus-off counts | Check session resets and the explicit bus_off_count parameter for direct API calls. |
| Native tests fail on Windows | Use WSL with GCC; POSIX shared-library flags are required. |
| idf.py not found | Activate the ESP-IDF environment before building. |
| Physical CAN has no ACK | After hardware review, check bitrate, common ground, two endpoint terminators and an active receiving node. Do not equate queue acceptance with ACK. |

Do not connect the prototype directly to automotive power or an in-service vehicle network. Hardware protection is preliminary.
