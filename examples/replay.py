#!/usr/bin/env python3
"""Reproduce scoped public example observations in a fresh temporary workspace."""
import argparse, hashlib, json, os, pathlib, shutil, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent
EXPECTED = {
    "01-combinational": (0, "passed", ["0","1","0","1"]),
    "02-capture": (0, "passed", ["0","1","0"]),
    "03-seeded-coverage": (3, "unchecked", None),
    "04-negative-control": (1, "failed", None),
    "05-unchecked-suite": (3, "unchecked", None),
}
WAVES = {"case01.twv": (0, "completed", 0), "case02.twv": (0, "completed", 0),
         "case03.twv": (1, "failed", 1), "case04.twv": (1, "failed", 2)}

def check(condition, detail):
    if not condition:
        raise RuntimeError(detail)

def cli_run(exe, cwd, args):
    p = subprocess.run([exe, *args], cwd=cwd, env=dict(os.environ, PATH=""),
                       capture_output=True, text=True, encoding="utf-8", timeout=120)
    return p.returncode, json.loads(p.stdout)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cli", required=True, type=pathlib.Path)
    ap.add_argument("--iverilog", type=pathlib.Path)
    ap.add_argument("--vvp", type=pathlib.Path)
    ap.add_argument("--case", choices=[*EXPECTED, "twv"], help="Optional single fixture")
    a = ap.parse_args()
    exe = a.cli.resolve()
    pin = json.loads((ROOT.parent/"qualification/current/release-pin.json").read_text(encoding="utf-8"))
    check(exe.name == "tangramic.exe", "Use the matching Windows x64 preview executable.")
    for name, entry in pin["packageFiles"].items():
        member=exe.parent/name
        check(member.is_file(), f"Package member missing: {name}")
        check(member.stat().st_size==entry["bytes"] and hashlib.sha256(member.read_bytes()).hexdigest()==entry["sha256"],
              f"Package member hash mismatch: {name}")
    check(bool(a.iverilog)==bool(a.vvp), "Specify both Icarus executables or neither")
    results=[]
    with tempfile.TemporaryDirectory(prefix="tangramic-public-replay-") as temp:
        work=pathlib.Path(temp)
        for name, (expected_exit, expected_status, values) in EXPECTED.items():
            if a.case and a.case!=name:
                continue
            d=work/name; shutil.copytree(ROOT/"dsl"/name,d)
            e,j=cli_run(exe,d,["check","testbench","--input","testbench/smoke.js"])
            check((e,j.get("status"))==(0,"passed"), (name,"syntax",e,j))
            for lane in ("rtl","netlist"):
                e,j=cli_run(exe,d,["run","testbench","--solution",".","--tb","smoke","--flow",lane])
                check((e,j.get("status"))==(expected_exit,expected_status),(name,lane,e,j.get("status")))
                if values is not None:
                    obs=[str(row["actual"]) for row in j["result"]["verification"]["runner"]["assertions"]]
                    check(obs==values,(name,lane,obs,values))
                results.append({"case":name,"lane":lane,"exit":e,"status":j["status"]})
            if a.iverilog and values is not None:
                subprocess.run([str(a.iverilog.resolve()),"-g2012","-s","tb","-o","oracle.vvp","rtl/design.sv","oracle.sv"],cwd=d,check=True,timeout=60)
                p=subprocess.run([str(a.vvp.resolve()),"oracle.vvp"],cwd=d,capture_output=True,text=True,check=True,timeout=60)
                obs=[line.split()[1] for line in p.stdout.splitlines() if line.startswith("OBS ")]
                check(obs==values,(name,"Icarus",obs,values))
                results.append({"case":name,"lane":"Icarus","values":obs})
        if not a.case or a.case=="twv":
            d=work/"twv";shutil.copytree(ROOT/"twv",d)
            for name,(expected_exit,expected_status,errors) in WAVES.items():
                e,j=cli_run(exe,d,["wave","analyze","--wave",name,"--binding","binding.json"])
                check((e,j.get("status"),j["analysis"]["errors"])==(expected_exit,expected_status,errors),
                      (name,e,j.get("status"),j.get("analysis")))
                results.append({"case":name,"exit":e,"status":j["status"],"errors":errors})
    print(json.dumps({"scope":"bounded public replay, not production qualification","results":results},indent=2))

if __name__ == "__main__":
    main()
