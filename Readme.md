# Live Analog and Digital Clock

**Project type:** Python Course Design  
**Language:** Python 3  
**Graphics library:** Turtle (Tkinter)

## Project overview

The Live Analog and Digital Clock is a desktop application developed with Python Turtle. It displays an analog clock and a digital clock using the computer's local time. It also shows the current date and weekday.

The project is organized into separate Python modules for the clock face, clock hands, and time calculations. This structure makes the program easier to understand, maintain, and test.

## Requirements and getting started

### Requirements

- Python 3.8 or newer
- Tkinter support (used by Python Turtle)
- A desktop environment that can display a graphics window
- No third-party Python packages are required

### Run the program

Open Terminal and change to the project folder. Then run:

```bash
python3 main.py
```

On Windows, use `python main.py` if `python3` is not available.

The clock window will open. Close the window to exit the program.

## Features

- Draws an analog clock face with hour numbers and 60 markers.
- Displays hour, minute, and second hands.
- Shows the current digital time.
- Displays the current date and weekday.
- Uses the computer's local time.
- Refreshes the display approximately every 200 milliseconds.

## Usage

1. Run `python3 main.py`.
2. Wait for the clock window to open.
3. Check that the analog hands move and the digital time updates.
4. Check that the date and weekday are displayed.
5. Close the clock window to finish.

## Code structure

| File | Purpose |
| --- | --- |
| `main.py` | Starts the Turtle window and schedules clock updates. |
| `clock_face.py` | Draws the clock face, hour numbers, markers, and digital display. |
| `clock_hands.py` | Calculates and draws the hour, minute, and second hands. |
| `clock_logic.py` | Calculates hand angles and formats the date and time information. |
| `tests/test_clock.py` | Contains automated tests for clock calculations and date formatting. |
| `test_cases.md` | Describes the project test cases. |

## How the clock works

The program reads the computer's local time and uses it to calculate the positions of the three clock hands. The angles are measured clockwise from the twelve o'clock position. The main program refreshes the display approximately every 200 milliseconds so that the clock stays up to date.

## Test plan

Run the automated tests from the project folder:

```bash
python3 -m unittest discover -s tests -v
```

The automated tests cover at least these cases:

| Test case | Input | Expected result |
| --- | --- | --- |
| Twelve o'clock | `12:00:00` | Hour, minute, and second hand angles are `0°`. |
| Sample time | `03:15:30` | Hand angles are `97.75°`, `93°`, and `180°`. |
| Date formatting | `30 December 2026` | `Wednesday, 30 December 2026`. |

The automated tests check the calculation logic. The graphics window must also be checked manually to confirm that the clock face appears correctly, the hands move, and the digital time, date, and weekday are visible.

## Group members and responsibilities

Replace the placeholders below with the actual names and contributions of all group members. Each member should contribute to the project and make their own commits to the shared GitHub or Gitee repository.

| Group member | Responsibility | Files or contribution |
| --- | --- | --- |
| Member 1: [muaz] | Clock face design | `clock_face.py`; clock circle, hour numbers, and minute markers |
| Member 2: [nen (naif)] | Clock hands | `clock_hands.py`; hour, minute, and second hands |
| Member 3: [heldanawit] | Time calculations | `clock_logic.py`; hand-angle calculations and date formatting |
| Member 4: [Name] | Integration, testing, and documentation | `main.py`, `tests/test_clock.py`, `test_cases.md`, and `README.md` |

## Course milestones

| Day | Course activity | Project work |
| --- | --- | --- |
| Day 1 | Set up Python, the development environment, and Git. | Check the environment and run a basic Python program. |
| Day 2 | Practice functions, file handling, and error handling. | Plan the clock modules and time calculations. |
| Day 3 | Choose the topic and build a working prototype. | Draw the clock face and implement the main clock features. |
| Day 4 | Complete the program, tests, and documentation; review another group's work. | Integrate the modules, run tests, update this README, and conduct peer review. |
| Day 5 | Present the project and answer questions. | Demonstrate the running clock and explain the code and test results. |

Push genuine project progress to GitHub or Gitee each working day. Record each member's actual contribution and commit evidence.

## Demo and submission checklist

- [ ] Confirm that `python3 main.py` opens the clock window.
- [ ] Check the moving hour, minute, and second hands.
- [ ] Check the digital time, date, and weekday.
- [ ] Run the automated tests and record the actual result.
- [ ] Complete `test_cases.md` with the test results.
- [ ] Add all group members' names and actual responsibilities.
- [ ] Push the project to GitHub or Gitee and include the repository link.
- [ ] Review another group's project and record feedback.
- [ ] Record a 2–3 minute screen video with an English voice explanation.
- [ ] Prepare the 5-minute group presentation and 2-minute Q&A.

## Grading criteria

| Criterion | Weight |
| --- | ---: |
| Functionality | 40% |
| Code quality | 20% |
| README and tests | 15% |
| Demo and Q&A | 15% |
| Peer evaluation | 10% |

## Limitations

- The clock uses the computer's local time.
- The application requires a desktop graphics environment with Tkinter support.
- The current project displays time and date; it does not provide alarms or time-zone selection.
