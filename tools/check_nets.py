#!/usr/bin/env python3
"""Reads VERA32-C64KBD-ADAPTER.sch back (wires, labels, pins, ground symbols, no-connect flags), works out its nets, and compares them with the wiring table of
the VERA32 repository (hardware/c64-keyboard-wiring.csv), pin by pin.

    python3 -I tools/check_nets.py [path/to/c64-keyboard-wiring.csv]
"""

import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "VERA32", "hardware", "c64-keyboard-wiring.csv")


def read_lib(path):
    """name -> list of (pin number, x, y, name, type) of a legacy library."""
    symbols = {}
    current = None
    for line in open(path):
        m = re.match(r"DEF (\S+) ", line)
        if m:
            current = m.group(1)
            symbols[current] = []
        m = re.match(r"X (\S+) (\S+) (-?\d+) (-?\d+) \d+ [UDLR] \d+ \d+ \d+ \d+ (\S)", line)
        if m and current:
            symbols[current].append((m.group(2), int(m.group(3)), int(m.group(4)), m.group(1), m.group(5)))
    return symbols


def main():
    symbols = read_lib(os.path.join(HERE, "VERA32-C64KBD-ADAPTER-cache.lib"))
    text = open(os.path.join(HERE, "VERA32-C64KBD-ADAPTER.sch")).read().split("\n")
    parent = {}

    def find(a):
        parent.setdefault(a, a)
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        parent[find(a)] = find(b)

    pins = {}          # (x, y) -> list of "J1.7" style names
    pin_node = {}
    labels = []
    noconn = set()
    i = 0
    while i < len(text):
        line = text[i]
        if line == "$Comp":
            lib = text[i + 1].split()[1]
            ref = text[i + 1].split()[2]
            pos = text[i + 3].split()
            x, y = int(pos[1]), int(pos[2])
            name = lib.replace(":", "_")
            for number, px, py, pname, ptype in symbols[name]:
                node = (x + px, y - py)                    # the matrix 1 0 0 -1: y is up in the library
                if ref.startswith("#PWR"):
                    union(node, "net:GND")
                elif ref.startswith("#FLG"):
                    pass
                else:
                    label = f"{ref}.{number}"
                    pin_node[label] = node
                    find(node)
            i += 1
            continue
        if line == "Wire Wire Line":
            a = text[i + 1].split()
            union((int(a[0]), int(a[1])), (int(a[2]), int(a[3])))
            i += 2
            continue
        if line.startswith("Text Label"):
            a = line.split()
            labels.append(((int(a[2]), int(a[3])), text[i + 1]))
            i += 2
            continue
        if line.startswith("NoConn"):
            a = line.split()
            noconn.add((int(a[2]), int(a[3])))
        i += 1
    for node, name in labels:
        union(node, "net:" + name)
    nets = {}
    for label, node in pin_node.items():
        nets.setdefault(find(node), []).append(label)

    def net_of(label):
        return find(pin_node[label])

    failures = 0

    def check(ok, what):
        nonlocal failures
        if not ok:
            print("FAIL:", what)
            failures += 1

    rows = [r for r in csv.DictReader(l for l in open(CSV) if not l.startswith("#"))]
    for r in rows:
        c64 = f"J2.{r['c64_pin']}"
        if not r["j18_pin"]:
            check(len(nets[net_of(c64)]) == 1 and pin_node[c64] in noconn, f"{c64} ({r['signal']}) should be alone with a no-connect flag")
            continue
        j18 = f"J1.{r['j18_pin']}"
        check(net_of(c64) == net_of(j18), f"{c64} ({r['signal']}) and {j18} ({r['j18_net']}) are not on the same net")
    gnd = find("net:GND")
    check(net_of("J1.3") == gnd and net_of("J1.31") == gnd and net_of("J1.25") == gnd and net_of("J2.1") == gnd and net_of("J3.2") == gnd, "GND, LSC, RESTORE_I and the LED cathode are on ground")
    check(net_of("J1.2") == net_of("J3.1") and net_of("J1.2") != gnd, "KBD_LED goes to the anode of the LED header")
    check(net_of("J1.21") == net_of("J2.3"), "RESTORE_8 goes to KBD_START")
    # every net has what it should: the nets other than ground have exactly two pins
    for node, members in nets.items():
        if node == gnd:
            continue
        check(len(members) == 2 or (len(members) == 1 and pin_node[members[0]] in noconn), f"net of {members}: two pins, or one with a no-connect flag")
    # every pin that is not on a net with another pin has a no-connect flag, and no flag is on a pin that is connected
    for label, node in pin_node.items():
        alone = len(nets[find(node)]) == 1
        check(not (alone and node not in noconn), f"{label} is not connected and has no no-connect flag")
        check(not (node in noconn and not alone), f"{label} has a no-connect flag and is connected")
    print("pins:", len(pin_node), " nets with 2 pins:", sum(1 for n, m in nets.items() if len(m) == 2), " ground pins:", len(nets[gnd]))
    print("check_nets:", "all checks passed" if failures == 0 else f"{failures} checks FAILED")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
