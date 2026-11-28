"""Package the integrated CJK master as the 2.2.13 release."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
MASTER = ROOT / 'dist/cjk-review-shark-top'
SOURCE = MASTER / 'LianshengLingguangti-CJKSharkTopReview.ttf'
OUT = ROOT / 'dist/lingguang-2.2.13'
STEM = 'LianshengLingguangti-2.2.13'
FONT = ROOT / 'fonts' / f'{STEM}-Variable.ttf'
NOTICES = (
    'UPSTREAM-COPYING.txt', 'ARPHICPL.TXT', 'ARPHICPL-zh_CN.TXT',
    'GlyphWiki-LICENSE.txt', 'OpenCC-LICENSE.txt', 'AnimCJK-COPYING.txt',
    'Unicode-LICENSE.txt',
)


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    with TTFont(SOURCE, lazy=True, recalcBBoxes=False, recalcTimestamp=False) as font:
        for record in font['name'].names:
            value = record.toUnicode()
            if record.nameID in (1, 3, 4, 5, 6, 16, 25):
                value = (value.replace(' CJK Shark Top Review', '').replace('CJKSharkTopReview', '')
                         .replace('中日韓鯊字審字', '').replace('中日韩鲨字审字', '')
                         .replace(' 中日韓試作', '').replace(' 한중일 시안', '')
                         .replace('2.232', '2.233').strip())
            elif record.nameID == 13:
                value += ' Packaged 2026-11-28 as Liansheng Lingguangti 2.2.13.'
            record.string = value
        font['head'].fontRevision = 2.233
        font.save(FONT)
    with TTFont(SOURCE) as master, TTFont(FONT) as release:
        assert all(master.reader[tag] == release.reader[tag]
                   for tag in master.reader.tables if tag not in {'head', 'name'})
        cmap = release.getBestCmap()
        assert len(cmap) == 21742
        assert all(ord(c) in cmap for c in '鲨鯊省劣雀娑挲裟車简繁かな한글')
        assert set(range(0xAC00, 0xD7A4)) <= cmap.keys()
        axis, = release['fvar'].axes
        assert (axis.axisTag, axis.minValue, axis.maxValue) == ('wght', 400, 650)
        assert release['name'].getName(1, 3, 1, 0x804).toUnicode() == '莲生灵光体'
        assert release['name'].getName(5, 3, 1, 0x409).toUnicode() == 'Version 2.233'
    readme = (ROOT / 'README-2.2.13.txt').read_bytes()
    (OUT / 'README.txt').write_bytes(readme)
    (OUT / FONT.name).write_bytes(FONT.read_bytes())
    package = OUT / f'{STEM}.zip'
    with ZipFile(package, 'w', ZIP_DEFLATED) as release:
        release.write(FONT, FONT.name)
        release.writestr('README.txt', readme)
        for name in NOTICES:
            release.write(ROOT / 'vendor' / name, 'licenses/' + name)
    with ZipFile(package) as release:
        assert release.testzip() is None
        assert release.read(FONT.name) == FONT.read_bytes()
    print(package)


if __name__ == '__main__':
    build()
