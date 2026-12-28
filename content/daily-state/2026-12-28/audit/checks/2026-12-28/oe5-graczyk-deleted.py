import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-graczyk-deleted', 'artifact': 'episode', 'type': 'objection', 'story': 'Graczyk oversight clash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'quoting Michael Graczyk.s deleted X reply')
    if not ctx.art_has(r'deleted (?:X )?(?:reply|post|tweet)|(?:reply|post|tweet)[^\n]{0,45}(?:was |later )deleted'):
        return ctx.fail('framing', q, 'Identify the quoted reply as deleted.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
