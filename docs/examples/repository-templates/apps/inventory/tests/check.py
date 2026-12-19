"""Funktionstest nach dotnet build / Functional test after dotnet build."""
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
APP, = (ROOT / 'bin/Debug/net11.0').glob('*.runtimeconfig.json')
DLL = APP.with_name(APP.name.removesuffix('.runtimeconfig.json') + '.dll')


def run(*args, expected=0, keys=''):
    process = subprocess.run(
        ['dotnet', DLL, *args], cwd=ROOT, timeout=20, input=keys,
        capture_output=True, encoding='utf-8')
    if process.returncode != expected:
        raise AssertionError((process.returncode, process.stderr))
    return process.stdout + process.stderr


def check(condition):
    if not condition:
        raise AssertionError('Prüfung fehlgeschlagen / Check failed')


run('--self-test')
example = ROOT / 'examples/report.json'
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / 'data.json'
    report = Path(folder) / 'result.json'
    run('examples/devices.json', report)
    check(json.loads(report.read_bytes()) == json.loads(example.read_bytes()))
    previous = report.read_bytes()
    run(path, report, expected=2)
    for bad in ['{', '{}', '{"devices":[null]}', '{"devices":null}', ' ' * 65537,
                '{"devices":[],"devices":[]}', '{"devices":[{}]}']:
        path.write_text(bad, encoding='utf-8')
        run(path, report, expected=2)
        check(report.read_bytes() == previous)
    device = {'inventoryNumber': 'X', 'serialNumber': 'S'}
    path.write_text(json.dumps({'devices': [device, device]}), encoding='utf-8')
    run(path, report, expected=2)
    check(report.read_bytes() == previous)
    path.write_text(json.dumps({'devices': [device]}), encoding='utf-8')
    run(path, path, expected=2)
    run(path, Path(folder) / 'missing' / 'result.json', expected=2)
    run(path, report)
    check(json.loads(report.read_bytes()) == {'schemaVersion': 1, 'findings': []})
print('Bestanden / Passed')
