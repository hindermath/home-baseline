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
    check('SN-1001, SN-1002' in run('--text', example, 'INV-104'))
    check('Matches: 0' in run('--text', example, 'INV-105'))
    check('missing' in run('--text', path, expected=2))
    for bad in ['{', '{}', '{"schemaVersion":1,"findings":[null]}',
                '{"schemaVersion":1,"findings":null}', ' ' * 65537,
                '{"schemaVersion":2,"findings":[]}',
                '{"schemaVersion":1,"findings":[],"findings":[]}']:
        path.write_text(bad, encoding='utf-8')
        run('--text', path, expected=2)
        result = run(keys=f'o\n{path}\nb\nq\n')
        check('Previous report' in result and result.count('SN-1001') == 3)
    path.write_text(json.dumps({'schemaVersion': 1, 'findings': []}), encoding='utf-8')
    result = run(keys=f's\nINV-104\no\n{path}\nb\nq\n')
    check(result.count('SN-1001') == 2 and result.count('Matches: 0') == 2)
print('Bestanden / Passed')
