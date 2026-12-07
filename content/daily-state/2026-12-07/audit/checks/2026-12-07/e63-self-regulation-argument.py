import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-self-regulation-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': 'Amodei argued honor systems fail if one lab defects'}


def check(ctx):
    return ctx.require('anthropic', r'no one should trust self-regulation by large tech companies as a complete solution', r'all it takes is the defection of one company to put the public at risk')


if __name__ == '__main__':
    run_cli(CLAIM, check)
