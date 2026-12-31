import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-allegations-no-findings', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'complaint contains allegations only with no judicial findings')
    r = r'unproven allegations|allegations only|no (?:judicial )?findings|allegations.{0,60}not (?:established|proven)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify complaint claims as unproven allegations, not findings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
