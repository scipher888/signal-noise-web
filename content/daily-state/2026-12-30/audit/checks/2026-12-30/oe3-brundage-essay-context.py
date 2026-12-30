import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-brundage-essay-context', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind intrusion', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-published policy essay by AI policy researcher Miles Brundage')
    p = r'\b(?:Brundage|his)\b[^.!?\n]{0,55}\b(?:essay|Substack)\b[^.!?\n]{0,45}\b(?:argues|makes the case|analysis)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the security-incentive argument as Brundage’s own policy commentary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
