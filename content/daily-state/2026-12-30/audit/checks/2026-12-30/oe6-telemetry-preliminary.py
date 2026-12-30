import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-telemetry-preliminary', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic telemetry and retention', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: preliminary')
    p = r'(?:local checks|desktop (?:checks|inspections)|fingerprinting (?:reports|claims))[^.!?\n]{0,105}(?:unverified|not independently (?:verified|confirmed))'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Flag the local fingerprinting reports as preliminary or unverified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
