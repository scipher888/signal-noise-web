import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot08-ergo-proprietary-engine', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Offline Ergo demo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'proprietary streaming inference engine')
    if not ctx.art_has(r'proprietary (?:streaming |inference |multi[- ]drive )*engine'):
        return ctx.fail('framing', q, 'Disclose that the streaming engine is proprietary.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
