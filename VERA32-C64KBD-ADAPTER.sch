EESchema Schematic File Version 4
EELAYER 30 0
EELAYER END
$Descr A4 11693 8268
encoding utf-8
Sheet 1 1
Title "VERA32 C64 keyboard adapter"
Date "2026-12-26"
Rev "1.0"
Comp "RetroBit Lab"
Comment1 "J18 (KEEB) of the VERA32 board to the keyboard connector of a Commodore 64"
Comment2 "hardware/C64-KEYBOARD.md and hardware/c64-keyboard-wiring.csv of the VERA32 repository"
Comment3 "Not built, not run on a board"
Comment4 ""
$EndDescr
$Comp
L RetroBitLab:CONN_C64KBD_1x20 J2
U 1 1 5FE0A002
P 8000 1200
F 0 "J2" H 8335 1335 50  0000 C CNN
F 1 "C64 KEYBOARD" H 8350 3250 50  0000 C CNN
F 2 "Connector_PinHeader_2.54mm:PinHeader_1x20_P2.54mm_Vertical" H 8000 1200 50  0001 C CNN
F 3 "~" H 8000 1200 50  0001 C CNN
	1    8000 1200
	1    0    0    -1  
$EndComp
$Comp
L Connector_Generic:Conn_01x02 J3
U 1 1 5FE0A003
P 5500 5400
F 0 "J3" H 5600 5300 50  0000 C CNN
F 1 "C64 LED" H 5495 5570 50  0000 C CNN
F 2 "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical" H 5500 5400 50  0001 C CNN
F 3 "~" H 5500 5400 50  0001 C CNN
	1    5500 5400
	1    0    0    -1  
$EndComp
NoConn ~ 2900 1200
Wire Wire Line
	2900 1300 3390 1300
Text Label 3390 1300 0    50   ~ 0
LED_A
Wire Wire Line
	2900 1400 3810 1400
$Comp
L power:GND #PWR01
U 1 1 5FE0A004
P 3810 1400
F 0 "#PWR01" H 3810 1650 50  0001 C CNN
F 1 "GND" H 3905 1440 50  0000 C CNN
F 2 "" H 3810 1400 50  0001 C CNN
F 3 "" H 3810 1400 50  0001 C CNN
	1    3810 1400
	1    0    0    -1  
$EndComp
$Comp
L power:PWR_FLAG #FLG02
U 1 1 5FE0A005
P 3810 1385
F 0 "#FLG02" H 3810 1310 50  0001 C CNN
F 1 "PWR_FLAG" H 3810 1235 50  0000 C CNN
F 2 "" H 3810 1385 50  0001 C CNN
F 3 "" H 3810 1385 50  0001 C CNN
	1    3810 1385
	1    0    0    -1  
$EndComp
Wire Wire Line
	2900 1500 3395 1500
Text Label 3395 1500 0    50   ~ 0
PB1
Wire Wire Line
	2900 1600 3400 1600
Text Label 3400 1600 0    50   ~ 0
PA4
Wire Wire Line
	2900 1700 3400 1700
Text Label 3400 1700 0    50   ~ 0
PA2
Wire Wire Line
	2900 1800 3400 1800
Text Label 3400 1800 0    50   ~ 0
PA0
Wire Wire Line
	2900 1900 3400 1900
Text Label 3400 1900 0    50   ~ 0
PB5
Wire Wire Line
	2900 2000 3400 2000
Text Label 3400 2000 0    50   ~ 0
PB0
Wire Wire Line
	2900 2100 3400 2100
Text Label 3400 2100 0    50   ~ 0
PB2
Wire Wire Line
	2900 2200 3400 2200
Text Label 3400 2200 0    50   ~ 0
PB6
Wire Wire Line
	2900 2300 3400 2300
Text Label 3400 2300 0    50   ~ 0
PA1
Wire Wire Line
	2900 2400 3400 2400
Text Label 3400 2400 0    50   ~ 0
PA6
Wire Wire Line
	2900 2500 3400 2500
Text Label 3400 2500 0    50   ~ 0
PA3
Wire Wire Line
	2900 2600 3400 2600
Text Label 3400 2600 0    50   ~ 0
PA5
Wire Wire Line
	2900 2700 3400 2700
Text Label 3400 2700 0    50   ~ 0
PB4
Wire Wire Line
	2900 2800 3400 2800
Text Label 3400 2800 0    50   ~ 0
PB7
Wire Wire Line
	2900 2900 3400 2900
Text Label 3400 2900 0    50   ~ 0
PA7
Wire Wire Line
	2900 3000 3400 3000
Text Label 3400 3000 0    50   ~ 0
PB3
NoConn ~ 2900 3100
Wire Wire Line
	2900 3200 3400 3200
Text Label 3400 3200 0    50   ~ 0
RESTORE_8
NoConn ~ 2900 3300
NoConn ~ 2900 3400
NoConn ~ 2900 3500
Wire Wire Line
	2900 3600 3400 3600
$Comp
L power:GND #PWR03
U 1 1 5FE0A006
P 3400 3600
F 0 "#PWR03" H 3400 3850 50  0001 C CNN
F 1 "GND" H 3505 3590 50  0000 C CNN
F 2 "" H 3400 3600 50  0001 C CNN
F 3 "" H 3400 3600 50  0001 C CNN
	1    3400 3600
	1    0    0    -1  
$EndComp
NoConn ~ 2900 3700
NoConn ~ 2900 3800
NoConn ~ 2900 3900
NoConn ~ 2900 4000
NoConn ~ 2900 4100
Wire Wire Line
	2900 4200 3400 4200
$Comp
L power:GND #PWR04
U 1 1 5FE0A007
P 3400 4200
F 0 "#PWR04" H 3400 4450 50  0001 C CNN
F 1 "GND" H 3500 4200 50  0000 C CNN
F 2 "" H 3400 4200 50  0001 C CNN
F 3 "" H 3400 4200 50  0001 C CNN
	1    3400 4200
	1    0    0    -1  
$EndComp
NoConn ~ 2900 4300
Wire Wire Line
	7700 1200 7200 1200
$Comp
L power:GND #PWR05
U 1 1 5FE0A008
P 7200 1200
F 0 "#PWR05" H 7200 1450 50  0001 C CNN
F 1 "GND" H 7195 1255 50  0000 C CNN
F 2 "" H 7200 1200 50  0001 C CNN
F 3 "" H 7200 1200 50  0001 C CNN
	1    7200 1200
	1    0    0    -1  
$EndComp
NoConn ~ 7700 1300
Wire Wire Line
	7700 1400 7200 1400
Text Label 7200 1400 2    50   ~ 0
RESTORE_8
NoConn ~ 7700 1500
Wire Wire Line
	7700 1600 7200 1600
Text Label 7200 1600 2    50   ~ 0
PB3
Wire Wire Line
	7700 1700 7200 1700
Text Label 7200 1700 2    50   ~ 0
PB6
Wire Wire Line
	7700 1800 7200 1800
Text Label 7200 1800 2    50   ~ 0
PB5
Wire Wire Line
	7700 1900 7200 1900
Text Label 7200 1900 2    50   ~ 0
PB4
Wire Wire Line
	7700 2000 7200 2000
Text Label 7200 2000 2    50   ~ 0
PB7
Wire Wire Line
	7700 2100 7200 2100
Text Label 7200 2100 2    50   ~ 0
PB2
Wire Wire Line
	7700 2200 7200 2200
Text Label 7200 2200 2    50   ~ 0
PB1
Wire Wire Line
	7700 2300 7200 2300
Text Label 7200 2300 2    50   ~ 0
PB0
Wire Wire Line
	7700 2400 7200 2400
Text Label 7200 2400 2    50   ~ 0
PA0
Wire Wire Line
	7700 2500 7200 2500
Text Label 7200 2500 2    50   ~ 0
PA6
Wire Wire Line
	7700 2600 7200 2600
Text Label 7200 2600 2    50   ~ 0
PA5
Wire Wire Line
	7700 2700 7200 2700
Text Label 7200 2700 2    50   ~ 0
PA4
Wire Wire Line
	7700 2800 7200 2800
Text Label 7200 2800 2    50   ~ 0
PA3
Wire Wire Line
	7700 2900 7200 2900
Text Label 7200 2900 2    50   ~ 0
PA2
Wire Wire Line
	7700 3000 7200 3000
Text Label 7200 3000 2    50   ~ 0
PA1
Wire Wire Line
	7700 3100 7200 3100
Text Label 7200 3100 2    50   ~ 0
PA7
Wire Wire Line
	5300 5400 4800 5400
Text Label 4800 5400 2    50   ~ 0
LED_A
Wire Wire Line
	5300 5500 4800 5500
$Comp
L power:GND #PWR06
U 1 1 5FE0A009
P 4800 5500
F 0 "#PWR06" H 4800 5750 50  0001 C CNN
F 1 "GND" H 4675 5485 50  0000 C CNN
F 2 "" H 4800 5500 50  0001 C CNN
F 3 "" H 4800 5500 50  0001 C CNN
	1    4800 5500
	1    0    0    -1  
$EndComp
Text Notes 595  660  0    80   ~ 0
VERA32-C64KBD-ADAPTER
Text Notes 2245 920  0    60   ~ 0
J18 of the VERA32 board (32 pin FFC, 1.25 mm, to KEEB) to the 20 pin keyboard connector of a Commodore 64.\nA passive adapter: no active part, no diode, no resistor. Nothing of it has been built or run on a board or a keyboard.
Text Notes 4290 1575 0    50   ~ 0
J1: the connector of the cable to J18,\nthe same 32 pins as J1 of the Atari\n130XE keyboard. The cable must keep\npin n at pin n: choose 52045 (bottom\ncontact) or 52044 (top) by the cable.
Text Notes 4315 2340 0    50   ~ 0
PAn (driven by the CIA 1 of the C64)\nare joined to OUT_(7-n) of KEEB,\nPBm (read by it) to IN_(7-m): the key\nPAn/PBm is byte n, bit m of the frame,\nits number in the KERNAL.
Text Notes 4305 3120 0    50   ~ 0
LSC (J18 pin 25) to GND: the strap\nthat tells KEEB that the keyboard is\na C64. KEEB reads LSC in every row of\nthe scan: low in all eight = C64 mode.
Text Notes 4325 3875 0    50   ~ 0
KBD_RESET (J18 pin 24) is not used:\nwith D5 fitted on the board it resets\nthe ESP32. RESTORE goes to KBD_START\n(pin 21): it is Pause/Break.
Text Notes 8900 1250 0    50   ~ 0
J2: 1 x 20 MALE pin header, 2.54 mm.\nThe keyboard ends in a 20 pin female\nsocket: pin 2 has no hole, so the header\nhas no pin 2 (cut it off). Pin 1 is at\nthe marked end of the socket.
Text Notes 8900 2100 0    50   ~ 0
RESTORE is a switch of its own between\nthe pins 1 and 3 of the keyboard (lines\nI and 8): pin 1 to GND, pin 3 to\nKBD_START. Pins 2 and 4: not connected.
Text Notes 8900 2800 0    50   ~ 0
Pinout: matrix diagram of Simon Inns\n(2010), checked against the program\nomiq/c64-keyboard-USB.
Text Notes 5835 5640 0    50   ~ 0
J3: the LED of the C64 case. KBD_LED is\nthe 5 V through R73 (220 ohm) on the\nVERA32 board. Pin 1 is the anode: the\npolarity of that cable is not known,\ncheck it before connecting.
Text Notes 900  6700 0    50   ~ 0
Library: RetroBitLab (J1 and J2), Connector_Generic and power of KiCad 5. PCB: not drawn yet. The footprints are in the fields of J1, J2 and J3.
Wire Wire Line
	3810 1400 3810 1385
Connection ~ 3810 1400
$Comp
L RetroBitLab:CONN_FFC_01x32 J1
U 1 1 6B30CFB7
P 2500 1200
F 0 "J1" H 2525 1330 50  0000 C CNN
F 1 "CONN_FFC_01x32" V 2770 -655 50  0000 C CNN
F 2 "RetroBitLab:MOLEX-FFC-1.25mm-RA-52044-3245" H 2500 1200 50  0001 C CNN
F 3 "https://www.lcsc.com/datasheet/C395296.pdf" H 2500 1200 50  0001 C CNN
F 4 "C395296" H 2500 1200 50  0001 C CNN "LCSC"
	1    2500 1200
	-1   0    0    -1  
$EndComp
$EndSCHEMATC
