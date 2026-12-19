import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

def test_packs_are_valid_json_and_have_required_fields():
    packs = list((ROOT/'packs').glob('*.json'))
    assert packs
    for p in packs:
        data = json.loads(p.read_text())
        assert data['default'] in {'allow','deny','require_approval'}
        assert isinstance(data['rules'], list)
        for r in data['rules']:
            assert r['id']
            assert r['tool']
            assert r['action'] in {'allow','deny','require_approval'}
