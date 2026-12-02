import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-frontierswe-score', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'FrontierSWE v2 at thirty-one point five percent'}


def check(ctx):
    return ctx.require('amazon', r'FrontierSWE v2\s*[:=–—-]?\s*(?:Ergo\s*[:=]?\s*)?31\.5\s*%', note='The benchmark name alone does not verify the score.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
