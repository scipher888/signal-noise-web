import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-telemetry-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Research telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported internal R&D telemetry through October/November 2026')
    p = r'(?:Anthropic (?:reports|reporting|published)|Anthropic.s (?:own|internal)|company[- ]reported).{0,180}(?:telemetry|researcher agent spend|internal R&D data)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the internal telemetry as Anthropic-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
