import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-sunday-backlash', 'artifact': 'episode', 'type': 'comparison', 'story': 'Graczyk oversight clash', 'quote': 'backlash over Anthropic researcher Michael Graczyk intensified on Sunday'}


def check(ctx):
    return ctx.require('anthropic2', r'By Sunday, the reply to Litt was all over X', r'Gary Marcus called the post .disturbing', r'The reply had all of 494 views when one X user took a screenshot')


if __name__ == '__main__':
    run_cli(CLAIM, check)
