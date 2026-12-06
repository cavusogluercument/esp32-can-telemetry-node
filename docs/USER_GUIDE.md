# User guide

## Hardware-free quick start

Use Python 3.9 or later. Run commands from the repository root. No third-party Python packages are needed for the simulation tools.

```sh
python -m software.can_simulator --cycles 10 | python -m software.can_decoder
python -m software.dashboard
```

Open http://127.0.0.1:8765. Select a scenario, pause or resume the display, or reset the session. Export the displayed session before closing the browser if you need its data. Stop the server with Ctrl+C. Use `--port 8080` if the default port is occupied.

```sh
python -m software.data_logger session.csv --cycles 60 --scenario bus_off --fault-start 20 --fault-length 5
```

This produces 60 rows, with no frames during cycles 20–24. The CLI runs without waiting for wall-clock time. Use a new output filename for each session. Missing values are empty cells, not zero.

## Firmware build

Install ESP-IDF 5.4.x and activate its environment. From the repository root:

```sh
cd firmware
idf.py set-target esp32
idf.py build
```

Target compilation remains unverified. Do not flash or connect a board until its pinout, supply and protection have been reviewed. See [hardware notes](../hardware/README.md).

## Host verification

Use Linux or WSL with GCC and Python. From the repository root run `python -m unittest discover -s tests -v`. Native tests require POSIX compiler options. See [validation status](VALIDATION_STATUS.md).
