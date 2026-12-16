def test_load(tmp_path):
    p = tmp_path / "k.json"
    p.write_text("{}")
    from keystore_vault.io import load
    assert load(str(p)) == {}
