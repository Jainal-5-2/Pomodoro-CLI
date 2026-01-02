# Pomodoro CLI

A simple command-line Pomodoro timer written in Python to help you manage work and break intervals effectively.

## Features

- Customizable work and break durations
- Configurable number of sessions
- Timer display in HH:MM:SS format
- Audio notifications (system beep or Termux TTS on Android)
- Graceful interruption handling
- Cross-platform compatibility

## Installation

1. Ensure Python 3 is installed on your system
2. Download `pomodoro-cli.py` to your desired directory

## Usage

### Basic Syntax
```bash
python pomodoro-cli.py -w <work_time> -b <break_time> -s <sessions>
```

### Arguments
- `-w` Work time (e.g., `25m`, `30s`, `1h`)
- `-b` Break time (e.g., `5m`, `10s`, `15m`)
- `-s` Number of sessions (integer)
- `-h` Show help message

### Time Format
- `s` = seconds (e.g., `30s`)
- `m` = minutes (e.g., `25m`)
- `h` = hours (e.g., `1h`)

### Examples

**Standard Pomodoro:**
```bash
python pomodoro-cli.py -w 25m -b 5m -s 4
```

**Custom intervals:**
```bash
python pomodoro-cli.py -w 50m -b 10m
```

**Short intervals:**
```bash
python pomodoro-cli.py -w 15m -b 5m -s 6
```

**With seconds:**
```bash
python pomodoro-cli.py -w 30s -b 10s -s 2
```

## Default Values
- Work time: 30 minutes
- Break time: 15 minutes
- Sessions: Infinite (until manually stopped)

## Audio Notifications
- **Linux/Windows/Mac:** System beep sound
- **Android (Termux):** Text-to-speech announcement (requires Termux API)

## Controls
- Press `Ctrl+C` to interrupt the timer at any time
- The current session count will be displayed before exit

## Requirements
- Python 3.x
- For Termux TTS: Install Termux API app and `termux-api` package

## Notes
- The timer runs in a continuous loop until the specified session count is reached or manually interrupted
- Time is displayed in real-time with HH:MM:SS format
- Each work/break cycle counts as one session