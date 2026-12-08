from pathlib import Path

from arsenal.forensics.amprente import amprenta_fisier, scaneaza, tip

PROBE = Path(__file__).parent / "probe"


def test_tip_din_magic():
    assert tip(b"\x89PNG") == "PNG"
    assert tip(b"%PDF-1.4") == "PDF"
    assert tip(b"PK\x03\x04") == "ZIP"
    assert tip(b"text") == "necunoscut"


def test_amprenta_png():
    fisa = amprenta_fisier(PROBE / "imagine.png")
    assert fisa["sha256"] == "ea3a9848da7e6c1d"


def test_scaneaza_toate(tmp_path):
    for nume in ("imagine.png", "note.txt", "arhiva.zip"):
        (tmp_path / nume).write_bytes((PROBE / nume).read_bytes())
    (tmp_path / "raport.pdf").write_bytes(b"%PDF-1.4")
    (tmp_path / "subfolder").mkdir()
    rezultat = scaneaza(tmp_path)
    assert [f["tip"] for f in rezultat] == ["ZIP", "PNG", "necunoscut", "PDF"]
