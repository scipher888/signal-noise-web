import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-frozen-activity', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'human activity had frozen twenty-three days earlier during a fictional pandemic'}


def check(ctx):
    return ctx.require('silent', r'synthetic July 2027 internet', r'human activity had stopped completely 23 days earlier, on June 22, 2027, following a fast-moving global pandemic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
