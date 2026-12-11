import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-pretraining-delay', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Model Seven', 'quote': 'delayed its next frontier pretraining run until January 2027'}


def check(ctx):
    return ctx.require('anthropic', r'Published\s*Dec 10, 2026', r'we’ve delayed pretraining for our next frontier model until January\b', note='January following the December 2026 announcement is January 2027.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
