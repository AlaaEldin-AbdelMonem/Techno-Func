from pathlib import Path
import re
from urllib.parse import unquote
root = Path(__file__).resolve().parents[1]
errors = []
for file in root.rglob('*.md'):
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
        if '://' in target or target.startswith(('#', 'mailto:')):
            continue
        path = unquote(target.split('#')[0])
        if path and not (file.parent / path).exists():
            errors.append(f'{file.relative_to(root)}: {target}')
if errors:
    raise SystemExit('\n'.join(errors))
print('Local Markdown links passed.')
