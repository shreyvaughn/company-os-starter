#!/usr/bin/env python3
"""Offline, zero-secret structural check for the public starter."""
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
required = [
    'README.md', 'AGENTS.md', 'CLAUDE.md', 'CONTROLS.md', 'TODO.md',
    '.gitignore', '.env.example', '.company-os/profile.yml',
    'context/company.md', 'context/customers.md', 'context/preferences.md',
    'context/decisions.md', 'context/sources.md', 'data/README.md',
    'data/sources.example.yml', 'api/README.md', 'workflows/README.md',
    'guardrails/POLICY.md', 'guardrails/action-matrix.yml', 'monitoring/README.md',
    'agents/README.md',
]
agent_cards = (
    'sales/lead-hunter', 'sales/outreach-writer', 'sales/call-analyst',
    'sales/proposal-builder', 'marketing/trend-spotter', 'marketing/ghostwriter',
    'marketing/video-editor', 'marketing/revenue-tracker',
    'operations/support-agent', 'operations/inbox-manager',
    'operations/bookkeeper', 'operations/contract-agent',
    'brain/business-brain', 'brain/chief-of-staff', 'brain/daily-briefer',
    'brain/quality-reviewer',
)
required += [f'agents/{card}.md' for card in agent_cards]
skills = ('company-os-onboard', 'capture-context', 'build-department-os',
          'do-first-task', 'capability-review', 'connect-data',
          'connect-tool', 'build-run', 'investigate-failure',
          'ghostwriter', 'call-analyst', 'proposal-builder', 'inbox-manager',
          'company-os-audit')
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
for client, route in (('AGENTS.md', '.agents/skills/company-os-onboard/SKILL.md'),
                      ('CLAUDE.md', '.claude/skills/company-os-onboard/SKILL.md')):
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
      f'{len(agent_cards)} agent cards, {len(skills)} canonical skills and Claude links, two onboarding routes, '
      'private paths ignored; no secrets read')
