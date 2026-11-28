"""Check execution metadata with a simulated subprocess, not a CFD result."""
from types import SimpleNamespace
import json
from scripts import run_study


def test_runner_records_exact_solver_command_and_threads(tmp_path, monkeypatch):
    for folder in ['cfg','meshes']:
        (tmp_path/folder).mkdir()
    for mesh in ['coarse','medium','fine']:
        (tmp_path/f'cfg/wedge_{mesh}.cfg').write_text('CFL_NUMBER= 5.0\n')
    solver=tmp_path/'SU2_CFD.exe';solver.write_bytes(b'test stub')
    monkeypatch.setattr(run_study,'__file__',str(tmp_path/'scripts/run_study.py'))
    monkeypatch.setattr(run_study.sys,'argv',['run_study','--su2',str(solver),'--name','test','--threads','3'])
    monkeypatch.setattr(run_study.platform,'platform',lambda:'test operating system')
    monkeypatch.setattr(run_study.platform,'processor',lambda:'test processor')
    recorded=[]
    def fake_run(command, **kwargs):
        if command[0]==str(solver):
            recorded.append(command)
            assert kwargs['env']['OMP_NUM_THREADS']=='3'
            kwargs['stdout'].write('All convergence criteria satisfied.\n')
        return SimpleNamespace(returncode=0)
    monkeypatch.setattr(run_study.subprocess,'run',fake_run)
    run_study.main()
    manifest=json.loads((tmp_path/'runs/test/run_manifest.json').read_text())
    assert len(recorded)==3
    assert [row['command'] for row in manifest['runs']]==recorded
    assert all(row['environment']=={'OMP_NUM_THREADS':'3'} for row in manifest['runs'])
    assert manifest['threads']==3 and manifest['os']
