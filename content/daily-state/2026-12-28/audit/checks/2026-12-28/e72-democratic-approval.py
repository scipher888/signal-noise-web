import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-democratic-approval', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Graczyk oversight clash', 'quote': 'under democratic approval such as congressional war declarations'}


def check(ctx):
    return ctx.require('anthropic2', r'Graczyk said it should be .democratic to some extent,. citing congressional declarations of war', note='The extent and approval mechanism were unspecified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
