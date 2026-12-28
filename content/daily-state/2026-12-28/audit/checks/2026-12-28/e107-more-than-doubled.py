import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-more-than-doubled', 'artifact': 'episode', 'type': 'comparison', 'story': 'Riemann eight K and Qwen', 'quote': 'more than doubled its four-attempt average'}


def check(ctx):
    return ctx.require('riemann', r'average pass@4 more than doubles, from 22\.45% to 46\.38%', note='Pass@4 counts problems with at least one success in four samples, not mean accuracy per attempt.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
