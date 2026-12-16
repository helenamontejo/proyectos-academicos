# State machines on ESP32

Embedded systems coursework, completed in April 2026 by Helena Montejo and Flavia Buitrón working as a pair. Written in C with ESP-IDF and FreeRTOS for an ESP32. Each exercise models the behaviour of the system with finite state machines (FSM).

## Exercises

| Folder | What it does |
|---|---|
| `a-led-button` | One FSM that controls an LED with a button. |
| `a-led-button-2fsm` | Two LED-and-button FSMs, one per LED (GPIO 18 and 19), run from the same loop. |
| `a-led-button-pfd` | Two LED-and-button FSMs, each in its own FreeRTOS task with a different priority. |
| `b-led-button` | LED and button with a timer (3 s). |
| `b-led-button-temp-2fsm` | Two LED, button and timer FSMs, with 3 s and 6 s. |
| `c-blink` | Blinking an LED with an FSM (3 s). |
| `extra-blink-2fsm` | Two blinking FSMs, with periods of 3 s and 1.5 s. |
| `c-extra-led-button-blink` | One LED-and-button FSM and one blinking FSM (5 s), on two LEDs. |
| `extra-led-button-blink-temp` | Three FSMs: LED and button, LED and button with timer (15 s) and blinking (1.5 s), on three LEDs. |
| `d-monitor` | A monitor FSM that supervises the state of the LED-and-button FSM and the blinking one. The most complete exercise. |

## Structure
Each folder is an ESP-IDF project: `main/` holds the code (`app_driver` for the hardware, `fsm` as the base of the state machines and one `fsm_*` per FSM) and `CMakeLists.txt` the build configuration.

## Build
With ESP-IDF installed, inside a folder:

    idf.py build
    idf.py flash monitor

The pins are defined in `main/app_driver.h` of each project.

## Notes
The `build/` folders and `sdkconfig` files are not included, because they are generated when building.
