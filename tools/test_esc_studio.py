#!/usr/bin/env python3
# @verifies [SPEC-FLIGHT-28] docs/SPECIFICATION.md
"""test_esc_studio.py <folder of python-imgui-esc-configurator> worker|screen
No board and no ESC: abstractx-fpga's simulated FPGA with model ESCs on the four motor wires (a known SiLabs chip, a
SiLabs signature no table holds, an Atmel chip, a silent wire; on the screen an ARM chip in place of the Atmel one).
worker: the plugin's worker reads every ESC, flashes one, changes a setting, and is refused what does not fit.
        At the end the models' memories are compared with what should have arrived.
screen: Studio loads the plugin and draws it; Read Settings and Flash are clicked. Runs under xvfb-run if there is one.
Exit code 4: skipped (the ESC repository, a module or the display is missing).
ESC_TEST_PICTURE=<file.png>: the screen test saves its last frame there. ESC_TEST_LOG=1: the click log."""
import json, os, pathlib, shutil, subprocess, sys, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent
WORKSPACE = HERE.parent.parent
SERVER = WORKSPACE / "abstractx-fpga/tools/esc_server.py"
SETTINGS_AT, LAYOUT, CHIP = 0x1A00, b"#A_H_30#", b"#BLHELI$EFM8B21#"        # the model on motor 1, abstractx-fpga esc_model.py
TIMEOUT_S = 60                                                           # one exchange; the simulated FPGA is slow, a loaded PC slower
bad = 0


def check(what, ok, value=""):
    global bad
    bad += not ok
    print(f"{'ok  ' if ok else 'BAD '} {what}{f': {value}' if value != '' else ''}", flush=True)
    return ok


def skipped(why):
    print(f"skipped: {why}")
    sys.exit(4)


def hex_file(path, start, data):
    lines = []
    for at in range(0, len(data), 16):
        row = data[at:at + 16]
        record = bytes([len(row), (start + at) >> 8, (start + at) & 0xFF, 0]) + row
        lines.append(":" + (record + bytes([-sum(record) & 0xFF])).hex().upper())
    path.write_text("\n".join(lines + [":00000001FF"]) + "\n")
    return str(path)


def image(settings, layout=LAYOUT, chip=CHIP, start=0x1800):
    """A short stand-in for a firmware file: 512 bytes of code, then a settings block with the names a real image carries."""
    code = bytes((i * 13 + 1) & 0xFE for i in range(SETTINGS_AT - start))
    block = bytearray(settings[:0x70])
    block[0x40:0x50], block[0x50:0x60], block[0x60:0x70] = layout.ljust(16), chip.ljust(16), b"Desk firmware".ljust(16)
    return start, code + bytes(block)


def png(path, pixels):
    """The last frame as a picture (rows of red, green, blue bytes), for a person to look at."""
    import struct, zlib
    height, width = pixels.shape[:2]
    rows = b"".join(b"\x00" + pixels[y, :, :3].tobytes() for y in range(height))
    part = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))      # noqa: E731
    pathlib.Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)) + part(b"IDAT", zlib.compress(rows)) + part(b"IEND", b""))


class Server:
    """tools/esc_server.py --sim of abstractx-fpga, on a port with a fixed name."""

    def __init__(self, folder, kinds=()):
        self.folder, self.port = pathlib.Path(folder), pathlib.Path(folder) / "esc-port"
        self.process = subprocess.Popen([sys.executable, str(SERVER), "--sim", "--link", str(self.port), "--save", str(folder), *kinds], stdout=subprocess.PIPE, text=True)
        self.first = self.process.stdout.readline()
        end = time.monotonic() + 180
        while not self.port.is_symlink():
            if self.process.poll() is not None or time.monotonic() > end: sys.exit("the ESC server gave no port")
            time.sleep(0.1)

    def stop(self):
        """-> what it printed; the models' memories are in the folder then."""
        self.process.terminate()
        try: return self.first + self.process.communicate(timeout=30)[0]
        except subprocess.TimeoutExpired: self.process.kill(); return self.first


def worker(esc_folder):
    sys.path.insert(0, str(esc_folder))
    try:
        from imgui_bundle_esc_config import backend_models as m
        from imgui_bundle_esc_config.settings_decoder import build_settings_payload, decode_settings_payload, get_editable_field_values
        from imgui_bundle_esc_config.worker import WorkerController
    except ImportError as e: skipped(e)
    with tempfile.TemporaryDirectory(prefix="esc-test-") as folder:
        folder = pathlib.Path(folder)
        os.environ["ESC_RECORDS"] = str(folder / "records")
        server = Server(folder)
        check("the server says it is a simulation", server.first.startswith("SIMULATION"), server.first.strip())
        controller = WorkerController(msp_probe_on_connect=True, fourway_timeout_s=TIMEOUT_S)
        controller.start()

        def do(command, until=None, seconds=600):
            """One command; every event up to the first of type `until`, or until an error."""
            controller.enqueue(command)
            events, end = [], time.monotonic() + seconds
            while time.monotonic() < end:
                events += controller.poll_events()
                if until and any(isinstance(e, (until, m.EventError)) for e in events):
                    time.sleep(0.3)
                    return events + controller.poll_events()
                time.sleep(0.02)
            return events

        of = lambda events, kind: [e for e in events if isinstance(e, kind)]             # noqa: E731
        error = lambda events: (of(events, m.EventError) or [m.EventError("")])[0].message      # noqa: E731
        try:
            events = do(m.CommandConnect(port=str(server.port)), m.EventMspIdentity)
            who = of(events, m.EventMspIdentity)
            check("connected; the port answers as INAV", bool(who) and who[0].fc_variant == "INAV", who and who[0])

            # ---- 1. what every ESC reports, before anything else
            events = do(m.CommandReadAllSettings(length=128), m.EventAllSettingsRead)
            said = {e.identity.motor_index: e.identity for e in of(events, m.EventEscIdentity)}
            first = {e.motor_index: e for e in of(events, m.EventSettingsLoaded)}
            read = {i: decode_settings_payload(e.data, e.address) for i, e in first.items()}
            check("INAV reports 8 motors, the interface 4 ESCs: four wires were asked", sorted(said) == [0, 1, 2, 3] and bool(of(events, m.EventAllSettingsRead)), sorted(said))
            if len(said) < 4 or sorted(read) != [0, 1, 2]:
                check("settings of ESC 1 to 3 came", False, f"{sorted(read)}; {error(events)}")
                return
            check("ESC 1: SiLabs chip from the table, its layout and chip names", said[0].signature == 0xE8B2 and said[0].chip is not None and
                  (read[0].layout_name, read[0].mcu_name) == (LAYOUT.decode(), CHIP.decode()), f"{said[0].chip_text()}, {read[0].layout_name}")
            check("ESC 2: a SiLabs signature no table holds is still read and shown as it came", said[1].answered and said[1].signature == 0xE807 and
                  said[1].chip is None and said[1].interface_mode == 1 and read[1].layout_name == "#S_H_50#" and read[1].firmware_name == "Old ESC",
                  f"{said[1].chip_text()}, revision {said[1].revision_text()}, {read[1].layout_name}, {read[1].firmware_name!r}")
            check("ESC 3: Atmel chip, settings from its EEPROM", said[2].interface_mode == 2 and read[2].layout_name == "#BS_NFET_30A#" and first[2].address == 0,
                  f"{said[2].bootloader_text()}, {read[2].layout_name}")
            check("ESC 4: nobody answers, and that is said with the reason", not said[3].answered and "SimonK" in said[3].reason and 3 not in read, said[3].reason)
            records = {e.motor_index: json.loads(pathlib.Path(e.path).read_text()) for e in of(events, m.EventRecordSaved)}
            check("a copy of each reading is on disk", sorted(records) == [0, 1, 2] and all(bytes.fromhex(records[i]["data"]) == first[i].data for i in records) and
                  records[1]["signature"] == "0xE807", sorted(records))

            # ---- 2. images that do not fit are refused, in words
            def flash(motor, name, start, data):
                do(m.CommandReadSettings(length=128, motor_index=motor), m.EventSettingsLoaded)
                return do(m.CommandFlashEsc(file_path=hex_file(folder / name, start, data), family="BLHeli_S"), m.EventFirmwareFlashed)

            settings = first[0].data
            e = error(flash(0, "other-layout.hex", *image(settings, layout=b"#C_L_20#")))
            check("ESC 1: an image for another layout is refused", "layout '#C_L_20#', the ESC reports layout '#A_H_30#'" in e, e)
            e = error(flash(0, "other-chip.hex", *image(settings, chip=b"#BLHELI$EFM8B10#")))
            check("ESC 1: an image for another chip is refused", "chip '#BLHELI$EFM8B10#', the ESC reports chip" in e, e)
            e = error(flash(0, "over-bootloader.hex", SETTINGS_AT, image(settings)[1][0x200:] + bytes(0x200)))
            check("ESC 1: an image that reaches the bootloader is refused", "bootloader of a EFM8BB21x starts at 0x1C00" in e, e)
            e = error(flash(1, "for-esc2.hex", *image(first[1].data, layout=b"#S_H_50#")))
            check("ESC 2: the unknown chip is not flashed", "0xE807 is not in the table" in e and "Nothing was erased" in e, e)
            changed = bytearray(first[1].data); changed[0x0B] = 2
            e = error(do(m.CommandWriteAllSettings(payloads={1: bytes(changed)}, old_payloads={}), m.EventSettingsWritten, seconds=60))
            check("ESC 2: nor are its settings written", "0xE807 is not in the table" in e, e)

            # ---- 3. the image that fits: copy, erase, write, read back
            start, data = image(settings)
            events = flash(0, "fits.hex", start, data)
            done = of(events, m.EventFirmwareFlashed)
            check("ESC 1: the fitting image is flashed and read back", bool(done) and done[0].verified and done[0].motor_index == 0, error(events))
            copies = [json.loads(pathlib.Path(e.path).read_text()) for e in of(events, m.EventRecordSaved)]
            copy = next((c for c in copies if c["kind"] == "flash-before"), None)
            check("before it, the two pages were copied to disk", copy is not None and copy["size"] == 1024 and
                  bytes.fromhex(copy["data"])[0x200:0x270] == settings[:0x70] and bytes.fromhex(copy["data"])[:0x200] == b"\xFF" * 0x200, copy and copy["address"])

            # ---- 4. one setting changed, written, read again
            events = do(m.CommandReadSettings(length=128, motor_index=0), m.EventSettingsLoaded)
            now = of(events, m.EventSettingsLoaded)
            if check("ESC 1 after the flash: the image's settings and name are read", bool(now) and now[0].data[:0x70] == data[0x200:], error(events)):
                decoded = decode_settings_payload(now[0].data, now[0].address)
                edits = get_editable_field_values(decoded) | {"MOTOR_DIRECTION": 2}
                payload = build_settings_payload(decoded, edits)
                events = do(m.CommandWriteAllSettings(payloads={0: payload}, old_payloads={0: now[0].data}), m.EventSettingsWritten)
                written = of(events, m.EventSettingsWritten)
                check("the motor direction is written and the page read back", bool(written) and written[0].verified, error(events))
                events = do(m.CommandReadSettings(length=128, motor_index=0), m.EventSettingsLoaded)
                again = of(events, m.EventSettingsLoaded)
                check("read again from the ESC: reversed", bool(again) and again[0].data[0x0B] == 2 and again[0].data[:0x70] == payload[:0x70], error(events))
            do(m.CommandExitPassthrough(), m.EventPassthroughState, seconds=60)
        finally:
            controller.stop()
            said_by_server = server.stop()

        # ---- 5. what really arrived in the models
        flash1 = (folder / "esc1.flash").read_bytes()
        wanted = bytearray(b"\xFF" * len(flash1))
        wanted[start:start + len(data)] = data
        wanted[SETTINGS_AT + 0x0B] = 2
        differs = next((i for i in range(len(wanted)) if flash1[i] != wanted[i]), None)
        check("model ESC 1 holds the image and the changed setting, and nothing else", differs is None, "" if differs is None else f"first difference at {differs:#06x}")
        for motor, name in ((1, "flash"), (2, "eeprom")):
            memory = (folder / f"esc{motor + 1}.{name}").read_bytes()
            at = SETTINGS_AT if name == "flash" else 0
            clean = bytearray(b"\xFF" * len(memory)); clean[at:at + 0x70] = first[motor].data[:0x70]
            check(f"model ESC {motor + 1} is as it was", memory == bytes(clean) and (folder / f"esc{motor + 1}.flash").read_bytes()[:SETTINGS_AT] == b"\xFF" * SETTINGS_AT)
        check("the wire was never driven from both sides", "wire driven by both sides at once: 0 times" in said_by_server, said_by_server.strip().splitlines()[-1])
        check("serial was switched off at the end", "4-way protocol off" in said_by_server)


def screen(esc_folder):
    try: import imgui_bundle, numpy, serial, yaml                               # noqa: F401
    except ImportError as e:
        sys.path.insert(0, str(HERE))
        import studio                                                           # the same way to a Python with the GUI library as the one command
        if os.environ.get("ESC_TEST_NESTED") or not shutil.which("uv"): skipped(e)
        os.environ["ESC_TEST_NESTED"] = "1"
        sys.exit(subprocess.call(studio.python_for(("imgui_bundle", "numpy", "yaml", "serial")) + [__file__, str(esc_folder), "screen"]))
    if not os.environ.get("ESC_TEST_DISPLAY"):                                  # never a window on somebody's desktop
        if not shutil.which("xvfb-run"): skipped("no xvfb-run")
        os.environ["ESC_TEST_DISPLAY"] = "1"
        sys.exit(subprocess.call(["xvfb-run", "-a", "-s", "-screen 0 1700x1100x24", sys.executable, __file__, str(esc_folder), "screen"]))
    sys.path.insert(0, str(WORKSPACE / "AbstractX"))
    from imgui_bundle import hello_imgui, imgui, immapp, implot
    import tools.visualizer.abstractx_studio as studio
    with tempfile.TemporaryDirectory(prefix="esc-test-") as folder:
        folder = pathlib.Path(folder)
        server = Server(folder, ["--escs", "silabs,silabs-unknown,arm,silent"])       # the Atmel kind is in the worker test
        os.environ |= {"ESC_RECORDS": str(folder / "records"), "ESC_PORT": str(server.port), "ESC_TIMEOUT_S": str(TIMEOUT_S), "ESC_NO_NETWORK": "1",
                       "ESC_CONFIG_LOG_DIR": str(folder / "logs"), "HOME": str(folder)}        # no preferences of a person are read or written
        p = studio.load_external_plugin(str(esc_folder / "studio_plugin/esc_plugin.py"))
        if not check("Studio loads the plugin", p is not None): server.stop(); return
        state = p.session.state
        studio.g_custom_plugins.append(p)
        studio.g_initial_tab = ""
        drawn, seen, clicks, frames, end = [], {}, [], 0, time.monotonic() + 420
        names = {"text": 0, "text_wrapped": 0, "text_disabled": 0, "text_colored": 1, "text_unformatted": 0}
        real = {n: getattr(imgui, n) for n in names}

        def gui():
            nonlocal frames
            frames += 1; drawn.clear()
            studio.render_gui()
            text = "\n".join(drawn)
            if state.connected and "start" not in seen and "Nothing read yet" in text: seen["start"] = text
            if "read" in clicks and state.status_text.startswith("Asked 4 ESC output(s): 3 answered, settings read from ESC 1, 2") and "No answer" in text: seen["read"] = text
            if "flash" in clicks and state.firmware_flash_stage == "failed" and "Flash refused" in text: seen["refused"] = text
            if "flash" in clicks: seen["last"] = text
            if "after" in clicks or time.monotonic() > end: hello_imgui.get_runner_params().app_shall_exit = True

        def register():
            def wait(key, seconds):
                until = time.monotonic() + seconds
                while key not in seen and time.monotonic() < until: ctx_now.yield_()
                return key in seen

            def body(ctx):
                nonlocal ctx_now
                ctx_now = ctx
                if wait("start", 60):
                    ctx.item_click("**/Read Settings##passthrough"); clicks.append("read")
                    if wait("read", 300):
                        settings = state.all_settings_raw_bytes[0]
                        state.firmware_local_file_path = hex_file(folder / "other-layout.hex", *image(settings, layout=b"#C_L_20#"))
                        state.firmware_local_family, state.firmware_flash_confirmed = "BLHeli_S", True
                        for _ in range(60):                                     # the button is far down the tab; an item outside the view has no name yet
                            if ctx.item_exists("**/Flash Local Firmware"): break
                            ctx.mouse_wheel_y(-3); ctx.yield_(2)
                        ctx.item_click("**/Flash Local Firmware"); clicks.append("flash")
                        wait("refused", 120)
                        ctx.mouse_wheel_y(1000); ctx.yield_(3)                  # back to the top, for the picture
                clicks.append("after")
            ctx_now = None
            imgui.test_engine.register_test(hello_imgui.get_imgui_test_engine(), "esc", "read and refuse").test_func = body

        def before():
            if frames == 5:
                engine = hello_imgui.get_imgui_test_engine()
                io = imgui.test_engine.get_io(engine)
                io.config_run_speed, io.config_log_to_tty = imgui.test_engine.TestRunSpeed.fast, bool(os.environ.get("ESC_TEST_LOG"))
                io.config_watchdog_warning, io.config_watchdog_kill_test, io.config_watchdog_kill_app = 900.0, 1200.0, 1500.0       # the simulated FPGA is slow
                imgui.test_engine.queue_tests(engine, imgui.test_engine.TestGroup.tests)
        run = hello_imgui.RunnerParams()
        run.app_window_params.window_geometry.size = (1600, 1000)
        run.use_imgui_test_engine, run.ini_disable, run.fps_idling.enable_idling = True, True, False
        run.callbacks.show_gui, run.callbacks.register_tests, run.callbacks.before_imgui_render = gui, register, before
        for n, at in names.items(): setattr(imgui, n, lambda *a, n=n, at=at: (drawn.append(a[at]), real[n](*a))[1])
        implot.create_context()
        try:
            immapp.run(run)
            if os.environ.get("ESC_TEST_PICTURE"): png(os.environ["ESC_TEST_PICTURE"], hello_imgui.final_app_window_screenshot())
        finally:
            implot.destroy_context()
            for n, f in real.items(): setattr(imgui, n, f)
            p.session.close()
            said_by_server = server.stop()
        start = seen.get("start", "")
        check("it connects to the port it was given and shows the warning", "Propellers off" in start and "Connected" in start, clicks)
        check("no motor sliders in Studio", "DSHOT Speed" not in start and "Safety is SAFE" not in start)
        read = seen.get("read", "")
        check("after Read Settings: a known chip with its layout", "EFM8BB21x (0xE8B2)" in read and "#A_H_30#" in read)
        check("the unknown chip with its raw signature, boot letter and name", "not in the table (0xE807)" in read and "0x63 'c'" in read and "#S_H_50#" in read and "Old ESC" in read)
        check("the 32-bit ESC as not supported yet, with what it answered", "ARM chip (BLHeli_32, AM32)" in read and "(0x1F06)" in read and "This kind is not supported yet." in read)
        check("the silent wire as silent, with the reason", "No answer." in read and "SimonK" in read)
        check("where the copies are", str(folder / "records") in read)
        refused = seen.get("refused", "")
        check("Flash with an image for another layout: refused on the screen, in words", "layout '#C_L_20#', the ESC reports layout '#A_H_30#'" in refused,
              "" if refused else (clicks, state.firmware_flash_stage, state.firmware_flash_message, state.status_text, state.firmware_flash_confirmed, state.firmware_local_file_path,
                                  [line for line in seen.get("last", "").splitlines() if any(w in line for w in ("Compat", "Family", "Flash", "Firmware", "ESC "))]))
        flash1 = (folder / "esc1.flash").read_bytes()
        check("and the model ESC was not touched", flash1[:SETTINGS_AT] == b"\xFF" * SETTINGS_AT and flash1[SETTINGS_AT + 0x40:SETTINGS_AT + 0x48] == LAYOUT)
        check("the wire was never driven from both sides", "wire driven by both sides at once: 0 times" in said_by_server)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[2] not in ("worker", "screen"): sys.exit(__doc__)
    esc = pathlib.Path(sys.argv[1]).resolve()
    if not (esc / "studio_plugin/esc_plugin.py").exists(): skipped(f"{esc} holds no studio_plugin/esc_plugin.py")
    if not SERVER.exists(): skipped(f"{SERVER} is missing")
    worker(esc) if sys.argv[2] == "worker" else screen(esc)
    print("FAILED" if bad else "passed")
    sys.exit(1 if bad else 0)
