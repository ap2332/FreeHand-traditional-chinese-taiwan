"""Build the version-specific Traditional Chinese interface overlay."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.2.2"
FILES = ("app.js", "i18n.js", "workbench.js",
         *(p.name for p in sorted((ROOT / "src/freehand/web").glob("locale-*.js"))))


def build(output: Path) -> Path:
    output.mkdir(parents=True, exist_ok=True)
    package = output / f"FreeHand-zh-TW-{VERSION}.zip"
    entries = {f"web/{name}": ROOT / "src/freehand/web" / name for name in FILES}
    entries.update({p.name: p for p in ROOT.glob("README*.md")})
    entries.update({name: ROOT / name for name in
                    ("LICENSE.md", "LICENSE-mit-0.md", "LICENSE-0bsd.md", "THIRD_PARTY_NOTICES.md")})
    assert '0.2.2' in (ROOT / "src/freehand/__init__.py").read_text()
    with ZipFile(package, "w", compression=ZIP_DEFLATED, compresslevel=9) as z:
        for name, path in sorted(entries.items()):
            info = ZipInfo(name, (2026, 12, 30, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, path.read_bytes())
    with ZipFile(package) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == set(entries)
        for name, path in entries.items():
            assert z.read(name) == path.read_bytes()
    (output / "SHA256SUMS.txt").write_text(f"{sha256(package.read_bytes()).hexdigest()}  {package.name}\n")
    return package


if __name__ == "__main__":
    print(build(ROOT / "dist-zh-tw"))
