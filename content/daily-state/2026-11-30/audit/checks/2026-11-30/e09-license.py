import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-license', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'an open-source Apache-2.0 agent runtime'}


def check(ctx):
    return ctx.require('istdrc', r'just open-sourced yet another agent runtime', r'creator announcing their own Apache-2\.0 repository')


if __name__ == '__main__':
    run_cli(CLAIM, check)
