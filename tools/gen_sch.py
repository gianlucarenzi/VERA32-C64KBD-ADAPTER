#!/usr/bin/env python3
"""Writes the KiCad 5 schematic of VERA32-C64KBD-ADAPTER (VERA32-C64KBD-ADAPTER.sch), its symbol library (C64KBD.lib) and its cache library, from the table below.

    python3 -I tools/gen_sch.py          (from the folder of the project)

The table is the one of hardware/c64-keyboard-wiring.csv of the VERA32 repository (tools/check_nets.py compares the two). Not run on a board.
"""

import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "VERA32-C64KBD-ADAPTER"

# J18 of the VERA32 board, pin by pin: (name of the pin, net on the adapter or None for a pin that is not connected, "GND" for ground)
J1 = [
    ("KBD_5V", None),        # 1
    ("KBD_LED", "LED_A"),    # 2   the 5 V through R73 (220 ohm) on the board: the anode of the LED of the C64
    ("GND", "GND"),          # 3
    ("IN_6", "PB1"),         # 4
    ("OUT_3", "PA4"),        # 5
    ("OUT_5", "PA2"),        # 6
    ("OUT_7", "PA0"),        # 7
    ("IN_2", "PB5"),         # 8
    ("IN_7", "PB0"),         # 9
    ("IN_5", "PB2"),         # 10
    ("IN_1", "PB6"),         # 11
    ("OUT_6", "PA1"),        # 12
    ("OUT_1", "PA6"),        # 13
    ("OUT_4", "PA3"),        # 14
    ("OUT_2", "PA5"),        # 15
    ("IN_3", "PB4"),         # 16
    ("IN_0", "PB7"),         # 17
    ("OUT_0", "PA7"),        # 18
    ("IN_4", "PB3"),         # 19
    ("RSC", None),           # 20
    ("KBD_START", "RESTORE_8"),  # 21
    ("KBD_SELECT", None),    # 22
    ("KBD_OPTION", None),    # 23
    ("KBD_RESET", None),     # 24  not used: with D5 fitted it resets the ESP32
    ("LSC", "GND"),          # 25  the strap: KEEB takes the keyboard for a C64
    ("OUT_FN", None),        # 26
    ("NC27", None),          # 27
    ("NC28", None),          # 28
    ("NC29", None),          # 29
    ("CAPS_LED", None),      # 30
    ("GND", "GND"),          # 31
    ("KBD_5V", None),        # 32
]

# the 20 pin connector of the keyboard of the C64 (hardware/C64-KEYBOARD.md)
J2 = [
    ("RESTORE_I", "GND"),    # 1
    ("NO_PIN", None),        # 2   the socket of the keyboard has no hole here: the header has no pin
    ("RESTORE_8", "RESTORE_8"),  # 3
    ("NC4", None),           # 4
    ("PB3", "PB3"),          # 5
    ("PB6", "PB6"),          # 6
    ("PB5", "PB5"),          # 7
    ("PB4", "PB4"),          # 8
    ("PB7", "PB7"),          # 9
    ("PB2", "PB2"),          # 10
    ("PB1", "PB1"),          # 11
    ("PB0", "PB0"),          # 12
    ("PA0", "PA0"),          # 13
    ("PA6", "PA6"),          # 14
    ("PA5", "PA5"),          # 15
    ("PA4", "PA4"),          # 16
    ("PA3", "PA3"),          # 17
    ("PA2", "PA2"),          # 18
    ("PA1", "PA1"),          # 19
    ("PA7", "PA7"),          # 20
]

J3 = [("LED_A", "LED_A"), ("LED_K", "GND")]    # the LED of the C64 case: anode, cathode

FP_J1 = "RetroBitLab:MOLEX-FFC-1.25mm-RA-52045-3245"
FP_J2 = "Connector_PinHeader_2.54mm:PinHeader_1x20_P2.54mm_Vertical"
FP_J3 = "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical"

# ---- the symbols ---------------------------------------------------------------------------------------------------------------------


def lib_j1(prefix=""):
    n = len(J1)
    out = ["#", "# J18_FFC_32", "#", f"DEF {prefix}J18_FFC_32 J 0 40 Y Y 1 F N",
           'F0 "J" -350 100 50 H V C CNN',
           f'F1 "{prefix}J18_FFC_32" -350 {-(n - 1) * 100 - 150} 50 H V C CNN',
           f'F2 "{FP_J1}" 0 0 50 H I C CNN', 'F3 "" 0 0 50 H I C CNN', "DRAW",
           f"S -700 50 0 {-(n - 1) * 100 - 50} 1 1 10 f"]
    for i, (name, _net) in enumerate(J1):
        out.append(f"X {name} {i + 1} 300 {-i * 100} 300 L 50 50 1 1 P")
    out += ["ENDDRAW", "ENDDEF"]
    return out


def lib_j2(prefix=""):
    n = len(J2)
    out = ["#", "# J_C64_KEYBOARD_20", "#", f"DEF {prefix}J_C64_KEYBOARD_20 J 0 40 Y Y 1 F N",
           'F0 "J" 350 100 50 H V C CNN',
           f'F1 "{prefix}J_C64_KEYBOARD_20" 350 {-(n - 1) * 100 - 150} 50 H V C CNN',
           f'F2 "{FP_J2}" 0 0 50 H I C CNN', 'F3 "" 0 0 50 H I C CNN', "DRAW",
           f"S 0 50 700 {-(n - 1) * 100 - 50} 1 1 10 f"]
    for i, (name, _net) in enumerate(J2):
        out.append(f"X {name} {i + 1} -300 {-i * 100} 300 R 50 50 1 1 P")
    out += ["ENDDRAW", "ENDDEF"]
    return out


STD_GND = """#
# power_GND
#
DEF power_GND #PWR 0 0 Y Y 1 F P
F0 "#PWR" 0 -250 50 H I C CNN
F1 "GND" 0 -150 50 H V C CNN
F2 "" 0 0 50 H I C CNN
F3 "" 0 0 50 H I C CNN
DRAW
P 6 0 1 0 0 0 0 -50 50 -50 0 -100 -50 -50 0 -50 N
X GND 1 0 0 0 D 50 50 1 1 W N
ENDDRAW
ENDDEF""".split("\n")

STD_FLAG = """#
# power_PWR_FLAG
#
DEF power_PWR_FLAG #FLG 0 0 N N 1 F P
F0 "#FLG" 0 75 50 H I C CNN
F1 "PWR_FLAG" 0 150 50 H V C CNN
F2 "" 0 0 50 H I C CNN
F3 "" 0 0 50 H I C CNN
DRAW
P 6 0 1 0 0 0 0 50 -40 75 0 100 40 75 0 50 N
X pwr 1 0 0 0 U 50 50 0 0 w
ENDDRAW
ENDDEF""".split("\n")

STD_CONN2 = """#
# Connector_Generic_Conn_01x02
#
DEF Connector_Generic_Conn_01x02 J 0 40 Y N 1 F N
F0 "J" 0 100 50 H V C CNN
F1 "Connector_Generic_Conn_01x02" 0 -200 50 H V C CNN
F2 "" 0 0 50 H I C CNN
F3 "" 0 0 50 H I C CNN
$FPLIST
 Connector*:*_1x??_*
$ENDFPLIST
DRAW
S -50 -95 0 -105 1 1 6 N
S -50 5 0 -5 1 1 6 N
S -50 50 50 -150 1 1 10 f
X Pin_1 1 -200 0 150 R 50 50 1 1 P
X Pin_2 2 -200 -100 150 R 50 50 1 1 P
ENDDRAW
ENDDEF""".split("\n")


def write_libs():
    with open(os.path.join(HERE, "C64KBD.lib"), "w") as f:
        f.write("\n".join(["EESchema-LIBRARY Version 2.4", "#encoding utf-8"] + lib_j1() + lib_j2() + ["#", "#End Library", ""]))
    with open(os.path.join(HERE, NAME + "-cache.lib"), "w") as f:
        f.write("\n".join(["EESchema-LIBRARY Version 2.4", "#encoding utf-8"] + STD_CONN2 + lib_j1("C64KBD_") + lib_j2("C64KBD_") + STD_GND + STD_FLAG + ["#", "#End Library", ""]))


# ---- the sheet -----------------------------------------------------------------------------------------------------------------------

X1, Y1 = 2600, 1200         # J1: its pin 1 (origin of the symbol); the pins are at x + 300
X2, Y2 = 8000, 1200         # J2: the pins are at x - 300
X3, Y3 = 5500, 5400         # J3: the pins at x - 200
STUB = 500

lines = []
stamp = [0x5FE0A000]


def ts():
    stamp[0] += 1
    return "%08X" % stamp[0]


pwr_count = [0]


def component(lib, ref, x, y, value, footprint, fields_xy, mirror=False):
    lines.append("$Comp")
    lines.append(f"L {lib} {ref}")
    lines.append(f"U 1 1 {ts()}")
    lines.append(f"P {x} {y}")
    fx, fy, vx, vy = fields_xy
    lines.append(f'F 0 "{ref}" H {fx} {fy} 50  0000 C CNN')
    lines.append(f'F 1 "{value}" H {vx} {vy} 50  0000 C CNN')
    lines.append(f'F 2 "{footprint}" H {x} {y} 50  0001 C CNN')
    lines.append(f'F 3 "~" H {x} {y} 50  0001 C CNN')
    lines.append(f"\t1    {x} {y}")
    lines.append("\t1    0    0    -1")
    lines.append("$EndComp")


def wire(x1, y1, x2, y2):
    lines.append("Wire Wire Line")
    lines.append(f"\t{x1} {y1} {x2} {y2}")


def label(x, y, orient, text):
    lines.append(f"Text Label {x} {y} {orient}    50   ~ 0")
    lines.append(text)


def noconn(x, y):
    lines.append(f"NoConn ~ {x} {y}")


def power(kind, x, y):
    pwr_count[0] += 1
    n = pwr_count[0]
    if kind == "GND":
        lines.append("$Comp")
        lines.append(f"L power:GND #PWR0{n:02d}")
        lines.append(f"U 1 1 {ts()}")
        lines.append(f"P {x} {y}")
        lines.append(f'F 0 "#PWR0{n:02d}" H {x} {y + 250} 50  0001 C CNN')
        lines.append(f'F 1 "GND" H {x} {y + 150} 50  0000 C CNN')
        lines.append(f'F 2 "" H {x} {y} 50  0001 C CNN')
        lines.append(f'F 3 "" H {x} {y} 50  0001 C CNN')
        lines.append(f"\t1    {x} {y}")
        lines.append("\t1    0    0    -1")
        lines.append("$EndComp")
    else:
        lines.append("$Comp")
        lines.append(f"L power:PWR_FLAG #FLG0{n:02d}")
        lines.append(f"U 1 1 {ts()}")
        lines.append(f"P {x} {y}")
        lines.append(f'F 0 "#FLG0{n:02d}" H {x} {y - 75} 50  0001 C CNN')
        lines.append(f'F 1 "PWR_FLAG" H {x} {y - 150} 50  0000 C CNN')
        lines.append(f'F 2 "" H {x} {y} 50  0001 C CNN')
        lines.append(f'F 3 "" H {x} {y} 50  0001 C CNN')
        lines.append(f"\t1    {x} {y}")
        lines.append("\t1    0    0    -1")
        lines.append("$EndComp")


def note(x, y, size, text):
    lines.append(f"Text Notes {x} {y} 0    {size}   ~ 0")
    lines.append(text.replace("\n", "\\n"))


def pin_net(x, y, net, side, flag_done):
    """A short wire from the pin to a label or a ground symbol, or a no-connect flag."""
    if net is None:
        noconn(x, y)
        return
    ex = x + STUB if side == "right" else x - STUB
    wire(x, y, ex, y)
    if net == "GND":
        power("GND", ex, y)
        if not flag_done[0]:
            power("FLAG", ex, y)
            flag_done[0] = True
    else:
        label(ex, y, 0 if side == "right" else 2, net)


def sheet():
    flag_done = [False]
    component("C64KBD:J18_FFC_32", "J1", X1, Y1, "J18_FFC_32", FP_J1, (X1 - 350, Y1 - 100, X1 - 350, Y1 + (len(J1) - 1) * 100 + 150))
    component("C64KBD:J_C64_KEYBOARD_20", "J2", X2, Y2, "C64 KEYBOARD", FP_J2, (X2 + 350, Y2 - 100, X2 + 350, Y2 + (len(J2) - 1) * 100 + 150))
    component("Connector_Generic:Conn_01x02", "J3", X3, Y3, "C64 LED", FP_J3, (X3 + 100, Y3 - 100, X3 + 100, Y3 + 250))
    for i, (_name, net) in enumerate(J1):
        pin_net(X1 + 300, Y1 + i * 100, net, "right", flag_done)
    for i, (_name, net) in enumerate(J2):
        pin_net(X2 - 300, Y2 + i * 100, net, "left", flag_done)
    for i, (_name, net) in enumerate(J3):
        pin_net(X3 - 200, Y3 + i * 100, net, "left", flag_done)

    note(900, 700, 80, "VERA32-C64KBD-ADAPTER")
    note(900, 850, 60, "J18 of the VERA32 board (32 pin FFC, 1.25 mm, to KEEB) to the 20 pin keyboard connector of a Commodore 64.\n"
                       "A passive adapter: no active part, no diode, no resistor. Nothing of it has been built or run on a board or a keyboard.")
    note(4300, 1300, 50, "J1: the connector of the cable to J18,\nthe same 32 pins as J1 of the Atari\n130XE keyboard. The cable must keep\npin n at pin n: choose 52045 (bottom\ncontact) or 52044 (top) by the cable.")
    note(4300, 2300, 50, "PAn (driven by the CIA 1 of the C64)\nare joined to OUT_(7-n) of KEEB,\nPBm (read by it) to IN_(7-m): the key\nPAn/PBm is byte n, bit m of the frame,\nits number in the KERNAL.")
    note(4300, 3300, 50, "LSC (J18 pin 25) to GND: the strap\nthat tells KEEB that the keyboard is\na C64. KEEB reads LSC in every row of\nthe scan: low in all eight = C64 mode.")
    note(4300, 4100, 50, "KBD_RESET (J18 pin 24) is not used:\nwith D5 fitted on the board it resets\nthe ESP32. RESTORE goes to KBD_START\n(pin 21): it is Pause/Break.")
    note(8900, 1250, 50, "J2: 1 x 20 MALE pin header, 2.54 mm.\nThe keyboard ends in a 20 pin female\nsocket: pin 2 has no hole, so the header\nhas no pin 2 (cut it off). Pin 1 is at\nthe marked end of the socket.")
    note(8900, 2100, 50, "RESTORE is a switch of its own between\nthe pins 1 and 3 of the keyboard (lines\nI and 8): pin 1 to GND, pin 3 to\nKBD_START. Pins 2 and 4: not connected.")
    note(8900, 2800, 50, "Pinout: matrix diagram of Simon Inns\n(2010), checked against the program\nomiq/c64-keyboard-USB.")
    note(6000, 5250, 50, "J3: the LED of the C64 case. KBD_LED is\nthe 5 V through R73 (220 ohm) on the\nVERA32 board. Pin 1 is the anode: the\npolarity of that cable is not known,\ncheck it before connecting.")
    note(900, 6700, 50, "Library: C64KBD.lib (J1 and J2), Connector_Generic and power of KiCad 5. PCB: not drawn yet. The footprints are in the fields of J1, J2 and J3.")

    body = ["EESchema Schematic File Version 4", "EELAYER 30 0", "EELAYER END", "$Descr A4 11693 8268", "encoding utf-8", "Sheet 1 1",
            'Title "VERA32 C64 keyboard adapter"', 'Date "2026-12-26"', 'Rev "1.0"', 'Comp "RetroBit Lab"',
            'Comment1 "J18 (KEEB) of the VERA32 board to the keyboard connector of a Commodore 64"',
            'Comment2 "hardware/C64-KEYBOARD.md and hardware/c64-keyboard-wiring.csv of the VERA32 repository"',
            'Comment3 "Not built, not run on a board"', 'Comment4 ""', "$EndDescr"]
    with open(os.path.join(HERE, NAME + ".sch"), "w") as f:
        f.write("\n".join(body + lines + ["$EndSCHEMATC", ""]))


def write_pro():
    text = f"""update=Fri 26 Dec 2026 12:00:00 PM CET
version=1
last_client=kicad
[general]
version=1
RootSch=
BoardNm=
[cvpcb]
version=1
NetIExt=net
[eeschema]
version=1
LibDir=
[eeschema/libraries]
[schematic_editor]
version=1
PageLayoutDescrFile=
PlotDirectoryName=./
SubpartIdSeparator=0
SubpartFirstId=65
NetFmtName=Pcbnew
SpiceAjustPassiveValues=0
LabSize=50
ERC_TestSimilarLabels=1
[pcbnew]
version=1
PageLayoutDescrFile=
LastNetListRead={NAME}.net
"""
    with open(os.path.join(HERE, NAME + ".pro"), "w") as f:
        f.write(text)
    with open(os.path.join(HERE, "sym-lib-table"), "w") as f:
        f.write('(sym_lib_table\n  (lib (name C64KBD)(type Legacy)(uri ${KIPRJMOD}/C64KBD.lib)(options "")(descr "J18 and the C64 keyboard connector of this adapter"))\n)\n')


if __name__ == "__main__":
    write_libs()
    sheet()
    write_pro()
    print("written:", NAME + ".sch", "C64KBD.lib", NAME + "-cache.lib", NAME + ".pro", "sym-lib-table")
