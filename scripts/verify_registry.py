import os
import sys

import yaml

try:
    with open('skills/roles/.registry.yaml', 'r', encoding='utf-8') as f:
        r = yaml.safe_load(f)
except (OSError, yaml.YAMLError) as e:
    print(f'ERROR: 加载 registry 失败: {e}')
    sys.exit(1)
registry = r or {}  # 空文件时 safe_load 返回 None
cards = registry.get('cards') or []
print(f'Total role cards: {len(cards)}')
issues = 0
for c in cards:
    p = os.path.join('skills/roles', c.get('path', ''))
    if not c.get('path') or not os.path.exists(p):
        print(f'MISSING: {p}')
        issues += 1
sys.exit(issues)
