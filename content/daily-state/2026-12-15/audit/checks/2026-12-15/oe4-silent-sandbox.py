import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-silent-sandbox', 'artifact': 'episode', 'type': 'objection', 'story': 'Silent Earth', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'21-run sandbox experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:synthetic web|sandbox experiment|simulated (?:post-human|world|internet)|post-human simulation)') else ctx.fail('framing', q, 'Make clear the experiment used a simulated environment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
