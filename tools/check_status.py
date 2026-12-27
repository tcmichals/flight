#!/usr/bin/env python3
"""Say which rows of docs/FLIGHT_READY.md are proven, and look for login details in the repositories.

@impl [SPEC-FLIGHT-23] docs/SPECIFICATION.md
@impl [SPEC-FLIGHT-24] docs/SPECIFICATION.md

Usage: check_status.py <workspace> [--run] [--list <file>]
Exit code 1 for a row that claims a proof which does not hold, a badly written row, or login details.
Open rows are no error; they only keep the gate closed.
"""
import argparse
import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET

BUILD = {"inav-real": "build"}
REPOS = ["flight", "inav", "inav-real", "AbstractX", "abstractx-fpga", "pio2", "cubie-a5e"]
ROW = re.compile(r"^\| ([A-Z]\d+) \| (.+?) \| (.+?) \| (.+?) \|$")
COMMENT = re.compile(r"//[^\n]*|/\*.*?\*/", re.S)
# "password: `x`", "password = 'x'", "sshpass -p x", "psk="x"". Values that only stand for one are fine.
LOGIN = re.compile(r"""(?:passw(?:or)?d|passphrase|psk|wifi_pass\w*)\W{0,3}\s*[:=]\W{0,3}[`"']([^`"'\s]{4,})[`"']|sshpass\s+-p\s*['"]?([^\s'"]{3,})""", re.I)
STANDS_FOR = re.compile(r"your|example|<|\$|\{|\*|password|passw|secret|my_|none|null", re.I)


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, errors="replace", check=False)


def source_state(repo):
    """The content of the last commit (not its id), plus the changes that are not committed."""
    return git(repo, "rev-parse", "HEAD^{tree}").stdout.strip() + git(repo, "diff", "HEAD").stdout


def run_tests(repo, build):
    """Run all tests and keep the result with the source it belongs to. ctest's own log is lost when somebody only lists the tests."""
    build = (repo / build).resolve()
    before = source_state(repo)
    subprocess.run(["cmake", "--build", str(build), "-j2"], check=True)
    report = build / "flight_status.xml"
    report.unlink(missing_ok=True)
    subprocess.run(["ctest", "--test-dir", str(build), "-j3", "--output-junit", str(report)], check=False)
    (build / "flight_status.source").write_text(before)


def last_results(repo, build):
    """-> test name: passed; and whether the source is still the tested one"""
    report, source = repo / build / "flight_status.xml", repo / build / "flight_status.source"
    if not report.exists() or not source.exists():
        return {}, False
    results = {t.get("name"): t.get("status") == "run" and t.find("failure") is None for t in ET.parse(report).getroot().iter("testcase")}
    return results, source.read_text() == source_state(repo)


def code(repo, commit, files):
    """The code of the files at a commit without comments and white space; None if a file is missing there."""
    text = []
    for name in files:
        listed = git(repo, "ls-tree", "-r", "--name-only", commit, "--", name)
        if listed.returncode or not listed.stdout:
            return None
        for path in listed.stdout.splitlines():
            text.append(path + "".join(COMMENT.sub("", git(repo, "show", f"{commit}:{path}").stdout).split()))
    return text


def judge(proof, workspace, tests):
    """-> (state, why); state is ok, open, old or bad"""
    kind, _, rest = proof.partition(" ")
    if proof == "open":
        return "open", ""
    if kind == "test":
        repo, _, name = rest.partition(":")
        if repo not in tests:
            return "bad", f"no tests known for {repo}"
        results, current = tests[repo]
        if not results:
            return "old", "tests have not run: use --run"
        if name not in results:
            return "bad", f"no test {name}"
        if not results[name]:
            return "bad", f"{name} FAILED"
        return ("ok", "") if current else ("old", f"{name} ran with other source")
    if kind == "doc":
        repo, _, path = rest.partition(":")
        return ("ok", "") if (workspace / repo / path).is_file() else ("bad", f"no file {rest}")
    if kind == "person":
        return ("ok", "") if re.fullmatch(r"\d{4}-\d\d-\d\d \S.*", rest) else ("bad", "date and name needed")
    if kind == "board" and (m := re.fullmatch(r"\d{4}-\d\d-\d\d ([\w-]+)@([0-9a-f]{7,40}) (\S+)", rest)):
        repo, files = workspace / m[1], m[3].split(",")
        then, now = code(repo, m[2], files), code(repo, "HEAD", files)
        if then is None or now is None:
            return "bad", "commit or file not found"
        return ("ok", "") if then == now else ("old", f"code changed since {m[2]}")
    return "bad", f"unknown proof '{proof}'"


def login_details(workspace):
    found = []
    for name in REPOS:
        if not (workspace / name / ".git").exists():
            continue
        lines = git(workspace / name, "grep", "-nIiE", "passw|passphrase|psk|wifi_pass", "--", ".", ":!*LICENSE*").stdout
        for line in lines.splitlines():
            path, number, text = line.split(":", 2)
            for m in LOGIN.finditer(text):
                if not STANDS_FOR.search(m[1] or m[2]):
                    found.append(f"{name}/{path}:{number}")
    return found


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("workspace", type=pathlib.Path)
    parser.add_argument("--run", action="store_true", help="run the tests first")
    parser.add_argument("--list", type=pathlib.Path)
    args = parser.parse_args()
    listing = args.list or pathlib.Path(__file__).resolve().parent.parent / "docs/FLIGHT_READY.md"

    if args.run:
        for repo, build in BUILD.items():
            run_tests(args.workspace / repo, build)
    tests = {repo: last_results(args.workspace / repo, build) for repo, build in BUILD.items()}

    errors, gate, gates, seen = 0, None, {}, set()
    for line in listing.read_text().splitlines():
        if line.startswith("## "):
            gate = line[3:] if line.startswith("## Gate") else None
            if gate:
                gates[gate] = [0, 0, 0]
                print(f"\n{gate}")
            continue
        if not gate or not line.startswith("| ") or line.startswith("| ID") or line.startswith("| :"):
            continue
        row = ROW.match(line)
        proofs = re.findall(r"`([^`]+)`", row[3]) if row else []
        if not proofs or row[1] in seen:
            print(f"  BAD   badly written or repeated row: {line[:70]}")
            errors += 1
            gates[gate][2] += 1
            continue
        seen.add(row[1])
        states = [judge(p, args.workspace, tests) for p in proofs]
        state = next(s for s in ("bad", "old", "open", "ok") if s in [x[0] for x in states])
        looked = bool(re.search(r"\d{4}-\d\d-\d\d", row[4]))
        errors += state == "bad"
        gates[gate][0] += state == "ok"
        gates[gate][1] += state == "ok" and looked
        gates[gate][2] += 1
        why = "; ".join(dict.fromkeys(w for _, w in states if w))
        print(f"  {state.upper():5} {row[1]:4} {row[2]}{' [' + why + ']' if why else ''}")

    found = login_details(args.workspace)
    errors += len(found)
    print("\nLogin details in the repositories: " + ("none found" if not found else ", ".join(found)))
    print("\nProven / with a second look / all")
    for name, (ok, looked, total) in gates.items():
        print(f"  {ok:2} / {looked:2} / {total:2}  {name}")
    ready = len(gates) == 5 and all(total and looked == total for _, looked, total in gates.values()) and not errors
    print("\nFLIGHT-READY" if ready else "\nNOT flight-ready")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
