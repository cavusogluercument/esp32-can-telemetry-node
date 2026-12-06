# Release candidate validation

The host suite passed 45 tests. See STAGE20_TEST_OUTPUT.txt for the run. Bus-off recovery counts are shared by the frame generator and supplied by CLI, CSV and browser session logic. Browser execution itself was not tested. The HTTP API remains stateless with a caller-supplied count. Target ESP-IDF compilation, remote CI, independent DBC validation, physical CAN and native KiCad ERC/DRC remain outstanding. This candidate is not automotive-qualified.
