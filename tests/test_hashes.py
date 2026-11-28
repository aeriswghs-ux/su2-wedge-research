import hashlib
import pytest
from scripts.check_hashes import check_manifest


def test_detects_modified_and_missing_file(tmp_path, capsys):
    data=tmp_path/'input.cfg'; data.write_bytes(b'original\n')
    manifest=tmp_path/'hashes'
    manifest.write_text(hashlib.sha256(data.read_bytes()).hexdigest()+'  input.cfg\n')
    assert check_manifest(tmp_path,manifest)==0
    data.write_bytes(b'changed\n')
    assert check_manifest(tmp_path,manifest)==1
    data.unlink()
    assert check_manifest(tmp_path,manifest)==1
    output=capsys.readouterr().out
    assert 'OK input.cfg' in output and 'MISMATCH input.cfg' in output and 'MISSING input.cfg' in output


def test_rejects_path_outside_project(tmp_path):
    manifest=tmp_path/'hashes'
    manifest.write_text('0'*64+'  ../outside\n')
    with pytest.raises(ValueError,match='Invalid'):
        check_manifest(tmp_path,manifest)
