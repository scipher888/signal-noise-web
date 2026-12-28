import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-deleted-screenshots', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'screenshots spread of a deleted reply'}


def check(ctx):
    return ctx.require('anthropic2', r'Michael Graczyk replied on X in a now-deleted tweet', r'The reply had all of 494 views when one X user took a screenshot', r'By Sunday, the reply to Litt was all over X')


if __name__ == '__main__':
    run_cli(CLAIM, check)
