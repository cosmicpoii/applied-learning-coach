"""Preview matching Obsidian notes. Write only a new, verified index on --apply."""
import argparse
import json
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--vault', type=Path)
p.add_argument('--project', required=True, help='Existing project note relative to the vault')
p.add_argument('--lecture', required=True, help='Existing study note relative to the vault')
p.add_argument('--apply', action='store_true')
a = p.parse_args()
if a.vault:
    roots = [a.vault.expanduser().resolve()]
else:
    config = Path.home() / 'Library/Application Support/obsidian/obsidian.json'
    if not config.is_file():
        p.error('请指定 --vault')
    roots = [Path(v['path']).resolve() for v in json.loads(config.read_text())['vaults'].values()]

pairs = []
for root in set(roots):
    if not (root / '.obsidian').is_dir():
        continue
    def select(relative):
        path = Path(relative)
        if path.is_absolute() or any(part.startswith('.') for part in path.parts):
            return []
        f = root / path
        return [f] if f.suffix.lower() == '.md' and f.is_file() and f.resolve() == f else []
    projects = select(a.project)
    lectures = select(a.lecture)
    if projects or lectures:
        print(root, '项目', [str(f.relative_to(root)) for f in projects],
              '课程', [str(f.relative_to(root)) for f in lectures])
    pairs.extend((root, x, y) for x in projects for y in lectures if x != y)
if len(pairs) != 1:
    p.error('没有唯一匹配，请指定 --vault、--project 和 --lecture')
root, x, y = pairs[0]
def link(f):
    path = f.relative_to(root).with_suffix('').as_posix()
    if any(c in path for c in '#^|[]\n\r'):
        p.error('请在 Obsidian 中手动核对特殊字符')
    return '[[' + path + '|' + f.stem + ']]'
body = '# 学习索引\n\n## 项目与课程\n\n- ' + link(x) + ' · ' + link(y) + '\n\n## 复习计划\n\n| 主题 | 等级 | 下次复习 |\n| --- | --- | --- |\n'
print(body)
if a.apply:
    folder = root / 'Applied Learning Coach'
    dest = folder / '学习索引.md'
    if folder.is_symlink() or dest.is_symlink():
        p.error('目标为符号链接，已停止')
    folder.mkdir(exist_ok=True)
    if dest.exists():
        if not dest.is_file() or not all(link(f) in dest.read_text(encoding='utf-8') for f in (x,y)):
            p.error('索引已有不同内容，未覆盖')
    else:
        with dest.open('x', encoding='utf-8') as fh:
            fh.write(body)
    print('已核对' if all(link(f) in dest.read_text(encoding='utf-8') for f in (x,y)) else '请复查', dest)
