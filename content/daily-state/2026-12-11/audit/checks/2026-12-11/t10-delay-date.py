import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-delay-date', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic Model Seven', 'quote': 'January 2027'}


def check(ctx):
    return ctx.require('anthropic', r'Published\s*Dec 10, 2026', r'delayed pretraining for our next frontier model until January\b', note='January is relative to the December 2026 announcement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
