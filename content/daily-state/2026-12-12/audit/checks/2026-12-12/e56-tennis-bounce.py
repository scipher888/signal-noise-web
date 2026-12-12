import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-tennis-bounce', 'artifact': 'episode', 'type': 'comparison', 'story': 'Tennis showcase', 'quote': 'marked a shot outside the line when it bounced inside'}


def check(ctx):
    return ctx.require('random_walker', r'The ball actually bounced inside the line but it is shown bouncing outside', note='Supports Narayanan’s observation, not an independent examination of the video.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
