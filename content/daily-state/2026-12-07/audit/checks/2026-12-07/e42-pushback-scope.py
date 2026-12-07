import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-pushback-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Writer study', 'quote': 'When pushed across four turns on sixty-five overrides'}


def check(ctx):
    return ctx.require('claude', r'When we pushed back on 65 Claude overrides across four turns')


if __name__ == '__main__':
    run_cli(CLAIM, check)
