# mice

`mice.py` is a Windows-focused mouse and keyboard activity simulator built with
PyAutoGUI. It continuously:

- switches between open windows with `Alt+Tab`;
- moves the mouse to random coordinates on the primary screen;
- occasionally scrolls the active window; and
- repeats the cycle until the user stops it.

The script is intended for situations where a computer should appear active,
such as preventing an idle timeout or status change. It does not click,
type, or intentionally interact with a specific application.

## What the script does

The active code in `mice.py` runs an endless loop. Each cycle performs the
following actions:

1. **Switch windows**
   - Chooses a random number from 1 through 9.
   - Holds `Alt` and presses `Tab` that many times.
   - Waits 0.5 seconds after each `Tab`.
   - Releases `Alt`.

2. **Move the mouse**
   - Chooses a random number of mouse moves from 2 through 5.
   - For each move, chooses random X/Y coordinates within the primary screen:
     - X: 100 through `screen width - 200`
     - Y: 100 through `screen height - 200`
   - Moves the mouse to those coordinates over 5 seconds.
   - Waits 10 seconds after each move.

3. **Scroll occasionally**
   - After each mouse move, there is a 30% chance of a random scroll.
   - After the complete mouse-movement section, there is a 50% chance of a
     random scroll.
   - A random scroll chooses:
     - direction: up or down;
     - amount: 3 through 15 scroll steps.
   - A scroll pauses for 2 seconds.

The script then starts another cycle. Because the number of moves and
Alt+Tab presses is random, cycle length varies. A typical cycle includes
2-5 moves of 5 seconds each, 10-second pauses after every move, 1-9
Alt+Tab presses with 0.5-second pauses, and any random scrolling.

## Requirements

- Windows
- PyAutoGUI
- A Python interpreter capable of running the script

The repository includes a Windows embedded Python distribution at
`python-3.14.11-embed-amd64\`. Its `Lib\site-packages` directory already
contains PyAutoGUI and its dependencies, so the bundled interpreter can be
used without installing packages.

If you use a regular Python installation instead, install PyAutoGUI:

```powershell
py -m pip install pyautogui
```

The script uses Windows `Alt+Tab`, so it is designed for Windows. PyAutoGUI
can operate on other platforms, but the current keyboard behavior is
Windows-oriented.

## Run the script

Open PowerShell or Command Prompt in the repository root, then use one of
the following options.

### Use the bundled embedded Python

```powershell
python-3.14.11-embed-amd64\python.exe mice.py
```

### Use a regular Python installation

```powershell
py mice.py
```

Or:

```powershell
python mice.py
```

The script prints:

```text
Press Ctrl+C to stop the script.
```

It then begins the endless activity loop.

## Stop the script

Press `Ctrl+C` in the terminal where the script is running. The script
catches `KeyboardInterrupt` and prints:

```text
Stopped by user.
```

PyAutoGUI's failsafe is enabled by the script:

```python
pyautogui.FAILSAFE = True
```

With the failsafe enabled, moving the mouse to a PyAutoGUI failsafe corner
can abort the current PyAutoGUI action by raising a `FailSafeException`.
The script does not catch that exception, so a failsafe stop may show a
Python traceback. The top-left corner is a failsafe point; the installed
PyAutoGUI version also defines the other three screen corners as failsafe
points.

If the terminal is not responsive or `Ctrl+C` does not stop the script
immediately, use the operating system's task manager to end the Python
process. Be careful not to terminate an unrelated Python process.

## Important behavior and safety notes

- **It controls the real keyboard and mouse.** `Alt+Tab` changes the active
  window, mouse movement changes the cursor position, and scrolling affects
  the currently active window.
- **It can interfere with normal use.** Do not use the script while typing,
  playing a game, presenting, or performing work that requires precise
  cursor control.
- **It affects the primary screen.** PyAutoGUI screen size and coordinates
  refer to the primary monitor. Multi-monitor behavior may vary.
- **It scrolls the active window.** A random scroll is sent to whichever
  application currently has focus.
- **It does not click or type.** The script only sends `Alt+Tab`, mouse
  movement, and scroll actions.
- **It may switch to a different window.** `Alt+Tab` cycles through open
  windows in the Windows task switcher.
- **It is endless.** The `while True` loop has no built-in duration or
  cycle-count limit.
- **It uses random values.** Window-switch count, mouse-move count,
  coordinates, scroll direction, scroll amount, and scroll chances vary.
- **It does not log activity.** The script prints only the startup message
  and the user-stop message.

## Troubleshooting

### `ModuleNotFoundError: No module named 'pyautogui'`

If using a regular Python installation, install PyAutoGUI:

```powershell
py -m pip install pyautogui
```

If using the bundled interpreter, run the command from the repository root
and confirm that:

```text
python-3.14.11-embed-amd64\Lib\site-packages\pyautogui
```

exists.

### The script switches the wrong window

The script does not select a specific application. `Alt+Tab` cycles through
the Windows task-switcher order, and the number of presses is random.

### Scrolling seems to affect the wrong application

Scroll actions are sent to the application that currently has focus.
The script's `Alt+Tab` actions may change focus before a random scroll.

### The script stops with a failsafe traceback

The mouse was moved to a PyAutoGUI failsafe corner, or a PyAutoGUI action
detected the cursor at a failsafe point. Move the mouse away from the corner
and start the script again. The script intentionally enables the failsafe;
it does not disable it.

### The script stops with a coordinate error

`get_random_coords()` uses `random.randint(100, width - 200)` and
`random.randint(100, height - 200)`. On a normal desktop screen these
ranges are valid. A very small screen or unusual screen-size report could
make the upper bound smaller than 100.

## File overview

- `mice.py` - the active PyAutoGUI activity loop.
- `README.md` - this usage and behavior documentation.
- `python-3.14.11-embed-amd64\` - bundled Windows embedded Python
  distribution with PyAutoGUI and related packages.
- `python-3.14.11-embed-amd64.zip` - zipped copy of the embedded Python
  distribution.
