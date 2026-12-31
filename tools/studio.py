#!/usr/bin/env python3
# @impl [SPEC-FLIGHT-30] docs/SPECIFICATION.md
"""AbstractX Studio with this project's screens: live view, checkout, and the ESC configurator if it is there.

  tools/studio.py                          a simulated flight on this PC (after inav-real/build.sh)
  tools/studio.py --flight hover           another one
  tools/studio.py --board root@<address>   INAV that already runs on the A7Z; nothing is started or changed there
  tools/studio.py --esc <folder>           a checkout of python-imgui-esc-configurator (or set ESC_CONFIGURATOR)"""
import argparse, os, pathlib, sys

FLIGHT = pathlib.Path(__file__).resolve().parent.parent
WORKSPACE = FLIGHT.parent

def command(a):
    """(command, environment)"""
    plugins = [WORKSPACE / "inav-real/checkout/checkout_plugin.py", WORKSPACE / "inav-real/studio/live_plugin.py"]    # the last one is in front
    if a.esc:
        esc = pathlib.Path(a.esc) / "studio_plugin/esc_plugin.py"
        if not esc.exists(): sys.exit(f"{esc} is missing")
        plugins.insert(0, esc)
    studio = WORKSPACE / "AbstractX/tools/visualizer/abstractx_studio.py"
    for f in (studio, *plugins):
        if not f.exists(): sys.exit(f"{f} is missing: run `repo sync`")
    if not a.board and not (WORKSPACE / "inav-real/build/inav/bin/SITL.elf").exists(): sys.exit("the simulated flight is not built: run inav-real/build.sh")
    env = os.environ | {"INAV_STUDIO": a.board or f"sim:{a.flight}", "ABSTRACTX_PATH": str(WORKSPACE / "AbstractX")}
    if a.board: env["ABSTRACTX_BOARD_IP"] = a.board.split("@")[-1]
    return [sys.executable, str(studio)] + [x for p in plugins for x in ("--plugin", str(p))], env

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--board", metavar="USER@ADDRESS")
    p.add_argument("--flight", default="rth")
    p.add_argument("--esc", default=os.environ.get("ESC_CONFIGURATOR"))
    p.add_argument("--print", action="store_true", help="show the command, do not start it")
    a = p.parse_args()
    line, env = command(a)
    if a.print: return print("INAV_STUDIO=" + env["INAV_STUDIO"], *line)
    os.execve(line[0], line, env)

if __name__ == "__main__": main()
