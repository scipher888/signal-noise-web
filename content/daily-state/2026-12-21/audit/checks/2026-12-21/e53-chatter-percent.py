import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-chatter-percent', 'artifact': 'episode', 'type': 'number', 'story': 'DeClaude backlash', 'quote': 'boosted tool-call chatter two hundred forty-nine percent'}


def check(ctx):
    return ctx.require('addysein2441', r'tool-call progress chatter jumping 249%', note='Author-reported log metric.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
