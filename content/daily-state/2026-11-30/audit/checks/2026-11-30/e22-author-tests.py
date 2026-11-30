import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-author-tests', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega benchmarks', 'quote': 'author-reported tests'}


def check(ctx):
    return ctx.require('framing', r'benchmark claims against pi are author-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
