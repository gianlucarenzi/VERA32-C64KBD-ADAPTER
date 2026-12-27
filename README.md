# VERA32-C64KBD-ADAPTER

A small passive adapter that lets the keyboard of a **Commodore 64** be plugged into the keyboard connector **J18** of the
[VERA32](https://github.com/gianlucarenzi/VERA32) single-board computer.

![the adapter, 3D view](images/VERA32-C64KBD-ADAPTER.png)

On one side there is the 32 pin FFC connector that goes to J18 of the VERA32 board; on the other side a 20 pin male header
that takes the female socket of the keyboard of the C64. There is nothing active on the board: no chip, no diode, no resistor.
The matrix of the keyboard is read by KEEB, the ATmega32A of the VERA32 board, and the firmware of the board does the rest.

**Status: designed, not built.** Nothing of this has been run on a VERA32 board (no board has been assembled yet) or on a
real C64 keyboard. What is checked, is checked on the PC (see "What is checked").

| | |
|---|---|
| Board | 2 layers, 22.5 x 55 mm, revision 1.0 |
| Design | KiCad 5 (schematic and PCB) |
| Parts | J1 FFC connector 1.25 mm, 32 pins (Molex 52044-3245 footprint, right angle, top contact, LCSC C395296: the same connector as at the keyboard end of the cable); J2 1 x 20 male pin header 2.54 mm; J3 1 x 2 pin header (LED) |

## How it is wired

The keyboard of the C64 is a matrix of 8 x 8 switches with no diodes, plus the RESTORE key, which is a switch of its own.
The 20 pin connector of the keyboard has 8 lines that the C64 drives (PA0..PA7, from the CIA 1) and 8 that it reads
(PB0..PB7). KEEB drives the rows OUT_0..OUT_7 of J18 and reads IN_0..IN_7, so the adapter joins PAn to `OUT_(7-n)` and PBm
to `IN_(7-m)`: with that order the frame that KEEB sends has the key PAn/PBm at byte n, bit m, which is the number of the
key in the KERNAL of the C64 (DEL is 0, RUN/STOP is 63).

| Keyboard pin | Line | J18 pin | J18 net |
|---|---|---|---|
| 1 | RESTORE | 3 | GND |
| 2 | no pin (no hole in the socket) | | |
| 3 | RESTORE | 21 | KBD_START |
| 4 | not used | | |
| 5 | PB3 | 19 | IN_4 |
| 6 | PB6 | 11 | IN_1 |
| 7 | PB5 | 8 | IN_2 |
| 8 | PB4 | 16 | IN_3 |
| 9 | PB7 | 17 | IN_0 |
| 10 | PB2 | 10 | IN_5 |
| 11 | PB1 | 4 | IN_6 |
| 12 | PB0 | 9 | IN_7 |
| 13 | PA0 | 7 | OUT_7 |
| 14 | PA6 | 13 | OUT_1 |
| 15 | PA5 | 15 | OUT_2 |
| 16 | PA4 | 5 | OUT_3 |
| 17 | PA3 | 14 | OUT_4 |
| 18 | PA2 | 6 | OUT_5 |
| 19 | PA1 | 12 | OUT_6 |
| 20 | PA7 | 18 | OUT_0 |

(`hardware/c64-keyboard-wiring.csv` in the VERA32 repository has the same table.)

* **The strap.** J18 pin 25 (`LSC`) is tied to GND on the adapter. An Atari keyboard never has `LSC` low in all eight rows
  of the scan; KEEB reads it in every row and, when it is low in all of them, takes the keyboard for a C64 and sends its
  frames with the id `03`. So one KEEB firmware serves the Atari keyboard and this one, and nothing has to be told to the
  board.
* **RESTORE** goes between GND and `KBD_START` (J18 pin 21); on the board it is the Pause/Break key.
* **The LED.** J3 takes the power LED of the C64 case: pin 1 (the anode) is `KBD_LED` of J18 pin 2, which is the 5 V through
  a 220 ohm resistor on the VERA32 board; pin 2 is GND. The polarity of the cable of the LED of a C64 case is not known:
  check it before connecting it.
* **Not used:** `KBD_RESET` (J18 pin 24: with the diode D5 fitted on the VERA32 board it resets the ESP32), `RSC`, `OUT_FN`,
  `KBD_SELECT`, `KBD_OPTION`, `CAPS_LED`, and the pins 1, 20, 22, 23, 26..30 and 32 of J18.

The keyboard ends in a 20 pin **female** SIP socket, 2.54 mm, and its pin 2 has no hole. J2 is a **male** header with
**no pin 2**: cut it off. Which end of the socket is pin 1 is not in the sources (it is the end with a small mark);
look at the keyboard before connecting, and mark pin 1 of J2 on the silkscreen if the board is changed.

## Files

| File | What |
|---|---|
| `VERA32-C64KBD-ADAPTER.sch`, `.kicad_pcb`, `.pro`, `.net` | the KiCad 5 project |
| `VERA32-C64KBD-ADAPTER-cache.lib` | the copies of the symbols that the schematic uses. All of them come from a library: J1 is `RetroBitLab:CONN_FFC_01x32`, J2 (the keyboard, pins named as the PA/PB lines) is `RetroBitLab:CONN_C64KBD_1x20`, J3 `Connector_Generic:Conn_01x02` (the project has no library of its own) |
| `VERA32-C64KBD-ADAPTER.pdf` | the schematic |
| `production/` | Gerber and drill files, to send to the board maker |
| `images/` | the 3D views and the copper layers; `ibom/ibom.html` is the interactive BOM |
| `output_job.sh`, `ibom.config.ini` | makes all the files above from the project (below) |
| `tools/check_nets.py` | reads the schematic back, works out its nets and compares them with `hardware/c64-keyboard-wiring.csv` of the VERA32 repository |
| `tools/gen_sch.py` | wrote the first draft of the schematic and its libraries from one table of pins (with a `C64KBD.lib` that the project no longer has: J1 and J2 are now symbols of RetroBitLab). **Do not run it on the project as it is now**: it writes the schematic again and loses what was changed in KiCad since |

## Making the files

`./output_job.sh` makes `production/` (the Gerber and drill files, and a zip of them next to the project), `images/`, `ibom/` and
the PDF of the schematic. It is the output job of the VERA32 repository with the paths of this project, and it uses the
tools of that repository, so it needs:

* a checkout of [VERA32](https://github.com/gianlucarenzi/VERA32), by default in `~/Progetti/VERA32` (`VERA32_REPO=path ./output_job.sh` for another place),
  and its requirements: KiCad 5 (a system one, or the AppImage as `kicad5`), `kicad-cli` of KiCad 7 or later, `gerbv`, `7z`, Python 3;
* the RetroBitLab library (`RetroBitLab.pretty`, the footprint of J1) in `~/Progetti/RetroBitLab-Library`.

The revision (1.0) is the Rev of the title block of the schematic. The BOM and the placement file for JLCPCB come out empty:
the three parts have no `LCSC` field, and the job keeps only parts that have one. They are the connectors of a board that is
meant to be soldered by hand.

`python3 tools/check_nets.py ../VERA32/hardware/c64-keyboard-wiring.csv` checks the schematic against the table of the
VERA32 repository.

## The firmware side

It is in the VERA32 repository: `hardware/C64-KEYBOARD.md` (pins, matrix, the keys and the characters they give, sources and
the points that are open), `firmware/keeb/` (KEEB: the strap and the frame `03`), `firmware/include/c64_keys.h` and
`firmware/components/v32sys/src/keymap.cpp` (the ESP32: the keys, SHIFT with the cursor and function keys, RESTORE, Caps Lock
as SHIFT together with C=). The test is `make -C firmware/host check-keeb-c64`.

## What is checked

On the PC only: the wiring table against the netlist of the VERA32 board, every key of the matrix through the model of KEEB
(with the ghost paths of a matrix with no diodes) and the keyboard layer of the ESP32, and the schematic of this project
against the same table (`tools/check_nets.py`). The layout of the PCB has no test of its own here.

## Open

* Which end of the socket of the keyboard is pin 1.
* The polarity of the cable of the LED.
* The contact side and the type of the FFC connector and of the cable: J1 is the right angle Molex 52044-3245, as at the keyboard end,
  while J18 of the VERA32 board is the vertical Molex 52045-3245 (hand-soldered, not assembled by JLCPCB). The contact side
  of every end must suit the cable that is used: not checked.
* The time that KEEB waits before it reads a row (20 us) with the capacitance of a C64 keyboard: not measured.

## Sources

The pinout is from the matrix diagram of Simon Inns (2010), as it is shown on
<https://bytesnbits.co.uk/commodore-64-usb-keyboard/>, and agrees on 16 lines with the sketch
<https://github.com/omiq/c64-keyboard-USB>; the keys of each line are those of the C64-Wiki
(<https://www.c64-wiki.com/wiki/Keyboard>). On RESTORE the sources differ: the diagram has it as a switch of its own between the
pins 1 and 3, the sketch reads it as a cell of the matrix; this adapter follows the diagram. The pictures of the site are not
in this repository: they belong to their authors.

## Licence

GNU General Public License, version 3, as for VERA32 itself: the text is in `LICENSE`. It covers the schematic, the PCB, the
libraries made for this project and the scripts. The pictures and sketches named under Sources belong to their authors and are
not part of it.
