"""Apply the approved glyph outlines to the integrated 2.2.13 font."""

from pathlib import Path
from runpy import run_path
from zipfile import ZIP_DEFLATED, ZipFile

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
STEM = 'LianshengLingguangti-2.2.14'
BASE = ROOT / 'fonts/LianshengLingguangti-2.2.13-Variable.ttf'
PATCH = ROOT / 'dist/2.2.14-glyph-revisions.ttf'
FONT = ROOT / 'fonts' / f'{STEM}-Variable.ttf'
OUT = ROOT / 'dist/lingguang-2.2.14'


def build():
    with TTFont(BASE, recalcTimestamp=False) as font, TTFont(PATCH) as patch:
        cmap = font.getBestCmap()
        for cp, donor in patch.getBestCmap().items():
            name = cmap[cp]
            assert not patch['glyf'][donor].isComposite()
            assert font['hmtx'][name][0] == patch['hmtx'][donor][0]
            font['glyf'][name] = patch['glyf'][donor]
            font['gvar'].variations[name] = patch['gvar'].variations[donor]
            font['hmtx'][name] = patch['hmtx'][donor]
        for record in font['name'].names:
            if record.nameID in (3, 5):
                record.string = record.toUnicode().replace('2.233', '2.234')
            elif record.nameID == 13:
                record.string = (record.toUnicode() +
                    ' Modified 2026-11-28 for 2.2.14: adjusted spacing, stroke ends, and curvature '
                    'in 33 Han glyphs, including U+722C, U+88F9, and the U+5C38 component group.')
        font['head'].fontRevision = 2.234
        font.save(FONT)
    OUT.mkdir(parents=True, exist_ok=True)
    readme = ROOT / 'README-2.2.14.txt'
    (OUT / 'README.txt').write_bytes(readme.read_bytes())
    (OUT / FONT.name).write_bytes(FONT.read_bytes())
    notices = run_path(str(ROOT / 'build-lingguang-2.2.13.py'))['NOTICES']
    package = OUT / f'{STEM}.zip'
    with ZipFile(package, 'w', ZIP_DEFLATED) as archive:
        archive.write(FONT, FONT.name)
        archive.write(readme, 'README.txt')
        for name in notices:
            archive.write(ROOT / 'vendor' / name, 'licenses/' + name)
    with ZipFile(package) as archive:
        assert archive.testzip() is None
        assert archive.read(FONT.name) == FONT.read_bytes()
    print(package)


if __name__ == '__main__':
    build()
