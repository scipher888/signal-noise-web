import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-test-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Bottega', 'quote': 'author-reported tests'}


def check(ctx):
    return ctx.require('framing', r'Author-written GitHub README.*benchmark claims against pi are author-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
