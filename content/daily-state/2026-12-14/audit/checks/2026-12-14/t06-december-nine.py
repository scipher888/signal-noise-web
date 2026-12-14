import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-december-nine', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic risk update', 'quote': 'December 9 taping'}


def check(ctx):
    return ctx.require('framing', r'December 9(?:th)? taping|taped.*December 9(?:th)?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
