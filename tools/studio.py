#!/usr/bin/env python3
# @impl [SPEC-FLIGHT-30] docs/SPECIFICATION.md
# @impl [SPEC-FLIGHT-28] docs/SPECIFICATION.md: the ESC configurator's tab, at the desk or through the board
"""AbstractX Studio with this project's screens: live view, checkout, and the ESC configurator if it is there.

  tools/studio.py                          a simulated flight on this PC (after inav-real/build.sh)
  tools/studio.py --flight hover           another one
  tools/studio.py --board root@<address>   INAV that already runs on the A7Z; nothing is started or changed there
  tools/studio.py --esc <folder>           a checkout of python-imgui-esc-configurator (or set ESC_CONFIGURATOR)
  tools/studio.py --esc <folder> --esc-sim              its tab connected to simulated ESCs: no board, no ESC
  tools/studio.py --esc <folder> --esc-board root@<a>   its tab connected to the ESCs behind the A7Z. Props off.
                                                        The E902's link program must run there, not the flight program.

If this Python has no imgui_bundle, Studio is started through `uv`, which fetches it (the first time from the network)."""
import argparse, importlib.util, os, pathlib, shutil, signal, subprocess, sys, tempfile, time

FLIGHT = pathlib.Path(__file__).resolve().parent.parent
WORKSPACE = FLIGHT.parent
NEEDS = ("imgui_bundle", "numpy", "yaml")                               # what Studio imports
PACKAGES = {"imgui_bundle": "imgui-bundle", "yaml": "pyyaml", "serial": "pyserial"}
ESC_TIMEOUT_S = {"sim": "30", "board": "10"}                            # one exchange: the simulated FPGA is about 60 times slower than a real one


def python_for(modules):
    """The command that runs a Python with these modules: this one, or `uv` fetching what is missing."""
    missing = [m for m in modules if importlib.util.find_spec(m) is None]
    if not missing: return [sys.executable]
    names = ", ".join(PACKAGES.get(m, m) for m in missing)
    if not shutil.which("uv"): sys.exit(f"this Python has no {names}, and there is no `uv` to fetch it: install one of the two")
    print(f"this Python has no {names}: starting Studio through uv", file=sys.stderr)
    return ["uv", "run", "--no-project"] + [x for m in modules for x in ("--with", PACKAGES.get(m, m))] + ["python"]


def command(a, find=python_for):
    """(command, environment)"""
    if a.esc_sim and a.esc_board: sys.exit("--esc-sim or --esc-board, not both")
    if (a.esc_sim or a.esc_board) and not a.esc: sys.exit("--esc <folder> is missing: the checkout of python-imgui-esc-configurator")
    if a.esc_board and a.board: sys.exit("--esc-board and --board exclude each other: the ESC link runs instead of the flight program")
    if a.fpga_sim and a.fpga_board: sys.exit("--fpga-sim or --fpga-board, not both")

    esc_only = bool(a.esc_sim or a.esc_board) and not a.board
    plugins = [] if esc_only else [WORKSPACE / "inav-real/checkout/checkout_plugin.py", WORKSPACE / "inav-real/studio/live_plugin.py"]    # the last one is in front
    if a.esc:
        esc = pathlib.Path(a.esc) / "studio_plugin/esc_plugin.py"
        if not esc.exists(): sys.exit(f"{esc} is missing")
        plugins.append(esc) if (a.esc_sim or a.esc_board) else plugins.insert(0, esc)
    want_fpga = bool(a.fpga or a.fpga_sim or a.fpga_board)
    if want_fpga:
        fpga_plugin = WORKSPACE / "abstractx-fpga/src/axfpga/studio_plugin.py"
        if not fpga_plugin.exists(): sys.exit(f"{fpga_plugin} is missing: run `repo sync`")
        plugins.append(fpga_plugin)

    studio = WORKSPACE / "AbstractX/tools/visualizer/abstractx_studio.py"
    for f in (studio, *plugins):
        if not f.exists(): sys.exit(f"{f} is missing: run `repo sync`")
    if not esc_only and not a.board and not (WORKSPACE / "inav-real/build/inav/bin/SITL.elf").exists():
        sys.exit("the simulated flight is not built: run inav-real/build.sh")
    env = os.environ | {"ABSTRACTX_PATH": str(WORKSPACE / "AbstractX")}
    if not esc_only:
        env["INAV_STUDIO"] = a.board or f"sim:{a.flight}"
    if a.board:
        env["ABSTRACTX_BOARD_IP"] = a.board.split("@")[-1]
    if a.fpga_sim:
        env["FPGA_STUDIO_TARGET"] = "sim"
    elif a.fpga_board:
        env["FPGA_STUDIO_TARGET"] = f"ssh {a.fpga_board}"
    cmd = find(NEEDS + (("serial",) if a.esc else ())) + [str(studio), "--no-builtin-flight"] + [x for p in plugins for x in ("--plugin", str(p))]
    return cmd, env


def esc_server(a, folder):
    """abstractx-fpga's serial port for ESC configurators, on a fixed name in `folder`. -> (process, port)"""
    server = WORKSPACE / "abstractx-fpga/tools/esc_server.py"
    if not server.exists(): sys.exit(f"{server} is missing: run `repo sync`")
    port = pathlib.Path(folder) / "esc-port"
    where = ["--sim"] if a.esc_sim else ["--", "ssh", a.esc_board]
    process = subprocess.Popen([sys.executable, str(server), "--link", str(port), *where])
    end = time.monotonic() + 180                                        # the first --sim builds the model
    while not port.is_symlink():
        if process.poll() is not None: sys.exit("the ESC server ended, see above")
        if time.monotonic() > end: process.terminate(); sys.exit("the ESC server gave no port in 3 minutes")
        time.sleep(0.1)
    return process, port


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--board", metavar="USER@ADDRESS")
    p.add_argument("--flight", default="rth")
    p.add_argument("--esc", default=os.environ.get("ESC_CONFIGURATOR"), metavar="FOLDER")
    p.add_argument("--esc-sim", action="store_true", help="the ESC tab on simulated ESCs")
    p.add_argument("--esc-board", metavar="USER@ADDRESS", help="the ESC tab on the ESCs behind the A7Z; never tried with a board")
    p.add_argument("--fpga", action="store_true", help="add the abstractx-fpga lights/RC/registers Studio tab")
    p.add_argument("--fpga-sim", action="store_true", help="add the FPGA tab connected to simulated spi_fabric RTL")
    p.add_argument("--fpga-board", metavar="USER@ADDRESS", help="add the FPGA tab connected over SSH to USER@ADDRESS")
    p.add_argument("--print", action="store_true", help="show the command, do not start it")
    a = p.parse_args()
    line, env = command(a)
    if a.print:
        parts = []
        if "INAV_STUDIO" in env: parts.append("INAV_STUDIO=" + env["INAV_STUDIO"])
        if "FPGA_STUDIO_TARGET" in env: parts.append(f"FPGA_STUDIO_TARGET='{env['FPGA_STUDIO_TARGET']}'")
        if a.esc_sim or a.esc_board:
            t_s = ESC_TIMEOUT_S["sim" if a.esc_sim else "board"]
            server = WORKSPACE / "abstractx-fpga/tools/esc_server.py"
            parts.append(f"[esc_server={server} {'--sim' if a.esc_sim else '-- ssh ' + a.esc_board} ESC_TIMEOUT_S={t_s}]")
        return print(*parts, *line)
    if not (a.esc_sim or a.esc_board): os.execvpe(line[0], line, env)
    with tempfile.TemporaryDirectory(prefix="esc-") as folder:
        server, port = esc_server(a, folder)
        env |= {"ESC_PORT": str(port), "ESC_TIMEOUT_S": ESC_TIMEOUT_S["sim" if a.esc_sim else "board"]}
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))           # still end both
        studio = subprocess.Popen(line, env=env)
        try: code = studio.wait()
        finally:
            for process in (studio, server):
                if process.poll() is None: process.terminate()
                try: process.wait(10)
                except subprocess.TimeoutExpired: process.kill()
    sys.exit(code)


if __name__ == "__main__": main()
