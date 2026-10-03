#!/usr/bin/env python3
"""Offline, zero-secret structural check for the public starter."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
required = [
    'README.md', 'AGENTS.md', 'CLAUDE.md', 'CONTROLS.md', 'TODO.md',
    '.gitignore', '.env.example', '.aios/profile.yml',
    'context/company.md', 'context/customers.md', 'context/preferences.md',
    'context/decisions.md', 'context/sources.md', 'data/README.md',
    'data/sources.example.yml', 'api/README.md', 'workflows/README.md',
    'guardrails/POLICY.md', 'guardrails/action-matrix.yml', 'monitoring/README.md',
]
skills = ('aios-onboard', 'capture-context', 'build-department-os',
          'do-first-task', 'capability-review', 'connect-data',
          'connect-tool', 'build-run', 'investigate-failure')
departments = ('design', 'brand', 'product', 'sales', 'marketing', 'operations')
errors = [f'missing {name}' for name in required if not (root / name).is_file()]
for department in departments:
    if not (root / 'departments' / department / 'README.md').is_file():
        errors.append(f'missing department {department}')
for skill in skills:
    canonical = root / '.agents/skills' / skill / 'SKILL.md'
    link = root / '.claude/skills' / skill
    if not canonical.is_file():
        errors.append(f'missing skill {skill}')
    elif not canonical.read_text().startswith(f'---\nname: {skill}\ndescription: '):
        errors.append(f'invalid skill metadata {skill}')
    if not link.is_symlink() or link.resolve() != canonical.parent:
        errors.append(f'broken shared skill link {skill}')
for client, route in (('AGENTS.md', '.agents/skills/aios-onboard/SKILL.md'),
                      ('CLAUDE.md', '.claude/skills/aios-onboard/SKILL.md')):
    if (root / client).is_file() and route not in (root / client).read_text():
        errors.append(f'missing onboarding route in {client}')
ignore = (root / '.gitignore').read_text() if (root / '.gitignore').is_file() else ''
for private in ('.env', 'data/local/', 'workflows/runs/', 'outputs/'):
    if private not in ignore.splitlines():
        errors.append(f'missing ignore rule {private}')
if (root / '.env').exists():
    errors.append('unexpected .env')
if errors:
    print('FAIL: ' + '; '.join(errors))
    sys.exit(1)
print(f'PASS: {len(required)} core files, {len(departments)} departments, '
      f'{len(skills)} canonical skills and Claude links, two onboarding routes, '
      'private paths ignored; no secrets read')
