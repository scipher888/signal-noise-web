import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-proposed-class', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'proposed class action')
    r = r'proposed[^.!?]{0,75}class action|putative class action|no class (?:has been |was )?certified'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Say the class action is proposed or that no class is certified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
