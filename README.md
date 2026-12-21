# Steam Next Fest

[![Code Quality][codacy-image]][codacy]

This repository contains Python code to play demos for [Steam Next Fest][steam-next-fest] events.

## Requirements

-   Install [Python][python] 3.10 or later.
-   Install the required packages:

```bash
pip install -r requirements.txt
```

- Install the following software:
  - [ArchiSteamFarm][github-ASF] (ASF)
  - [SteamWebPipes][github-SWP] (SWP)

For ASF, make sure that [IPC][wiki-ASF-IPC] is toggled ON.
This is the default value.

For SWP, compile the software and edit the URL from `0.0.0.0` to `127.0.0.1` in `bin/Release/settings.json`:

```json
{
    "Location": "ws://127.0.0.1:8181",
    "DatabaseConnectionString": "",
    "X509Certificate": "cert.pfx"
}
```

## Usage

### Configuration

Set the required `STEAM_DEMO_APP_IDS` environment variable to a comma-separated list of demo app IDs.
Replace the example values below with the IDs for the current event.

On Linux or macOS:

```bash
export STEAM_DEMO_APP_IDS="123456,789012"
```

On Windows (Command Prompt):

```cmd
set "STEAM_DEMO_APP_IDS=123456,789012"
```

### Basic Usage

- First, run SWP.

- To listen to Steam's events via WebSocket, run:

```bash
python run_SteamWebPipes.py
```

- Then, run ASF.

- To send commands to ASF via IPC, run:

```bash
python run_ASF_IPC.py
```

### Scheduled Demo Playing

To automatically play demos at regular intervals (default: every 30 minutes):

```bash
python run_scheduled.py
```

The interval can be changed with the `interval` variable in `run_scheduled.py`.
Failed sessions are logged and retried at the next interval.

### Progress Tracking

The script automatically tracks successfully played demos in `played_demos.json`.
Already-played demos are skipped on subsequent runs, while failed attempts remain eligible for retry.

## Features

- **Logging**: All operations are logged with timestamps and severity levels.
- **Retry Logic**: ASF commands are retried up to 3 times on failure.
- **Progress Tracking**: Successfully played demos are saved and skipped in future runs.
- **Scheduling**: Option to run demos automatically at intervals.
- **Configuration**: Required app IDs are read from the environment, with no hard-coded demo list.

## Troubleshooting

### Configuration Errors

- Set `STEAM_DEMO_APP_IDS` before running the ASF or scheduler entry points.
- Use a comma-separated list of positive integer app IDs without other text.

### ASF Connection Issues

- Ensure ASF is running and IPC is enabled (default: ON).
- Check that the ASF IPC password is set correctly if authentication is enabled.
- Verify network connectivity to `localhost` on the ASF IPC port.

### SteamWebPipes Connection Errors

- Make sure SWP is running before starting `run_SteamWebPipes.py`.
- Verify the WebSocket URL is `ws://127.0.0.1:8181` in SWP's `settings.json`.
- Check that the certificate (`cert.pfx`) exists in the SWP directory.

### Demo Not Playing

- Confirm the app ID corresponds to a valid Steam Next Fest demo.
- Check ASF logs for errors when sending `addlicense` or `play` commands.
- Ensure your Steam account has access to the demo.

### Progress File Issues

- If `played_demos.json` becomes corrupted, delete it to reset progress.
- The file is created in the current working directory.

## Tests

```bash
python -m unittest discover -s tests -v
```

## References

- The [official webpage][steam-next-fest] for Steam Next Fest
- SteamDB's [list of sales and events][steamdb-event-games]
- SteamDB's [change history][steamdb-demo-history]
- Steam's [web API][steam-api-calls] to retrieve lists of apps on the Steam store
- [Unofficial documentation][steam-api-doc] for Steam's web API
- Useful software:
  - [`JustArchiNET/ArchiSteamFarm`][github-ASF]
  - [`deluxghost/ASF_IPC`][asf-ipc-wrapper]: a wrapper for ASF IPC
  - [`xPaw/SteamWebPipes`][github-SWP]
  - [`websockets`][pypi-websockets] on PyPI: a library for building WebSocket servers and clients
  - [`ValvePython/steam`][steam-python-package]: a Python module for interacting with Steam
  - [`ValvePython/steamctl`][steamctl-python]: a command-line utility for Steam

<!-- Definitions -->

[steam-next-fest]: <https://store.steampowered.com/sale/nextfest>
[python]: <https://www.python.org/downloads/>
[github-ASF]: <https://github.com/JustArchiNET/ArchiSteamFarm>
[github-SWP]: <https://github.com/xPaw/SteamWebPipes>
[wiki-ASF-IPC]: <https://github.com/JustArchiNET/ArchiSteamFarm/wiki/IPC>
[steamdb-event-games]: <https://steamdb.info/sales/>
[steamdb-demo-history]: <https://steamdb.info/history/>
[steam-api-calls]: <https://github.com/woctezuma/steam-store-snapshots>
[steam-api-doc]: <https://steamapi.xpaw.me/>
[asf-ipc-wrapper]: <https://github.com/deluxghost/ASF_IPC>
[pypi-websockets]: <https://pypi.org/project/websockets/>
[steam-python-package]: <https://github.com/ValvePython/steam>
[steamctl-python]: <https://github.com/ValvePython/steamctl>
[codacy]: <https://app.codacy.com/gh/woctezuma/steam-next-fest/>
[codacy-image]: <https://api.codacy.com/project/badge/Grade/7a64d60f823a4c8bb38217055abf3cb1>
