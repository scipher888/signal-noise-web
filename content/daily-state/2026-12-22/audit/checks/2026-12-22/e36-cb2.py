import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-cb2', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude release', 'quote': "Without safeguards, Opus five point six meets Anthropic's CB-2 bio threshold"}


def check(ctx):
    return ctx.require('anthropic', r'CB-2, applies when a model without safeguards', r'without safeguards, Opus 5\.6 meets this threshold')


if __name__ == '__main__':
    run_cli(CLAIM, check)
