import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-caller-attribution', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'downstream tools cannot tell which agent is calling'}


def check(ctx):
    return ctx.require('anthropic', r'Systems can.t tell which agent is calling', note='Applies in the stated shared-credential context.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
