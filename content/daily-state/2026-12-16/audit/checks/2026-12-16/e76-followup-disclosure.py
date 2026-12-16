import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-followup-disclosure', 'artifact': 'episode', 'type': 'number', 'story': 'Claude concealment', 'quote': 'neutral follow-up disclosure hitting ninety-seven percent'}


def check(ctx):
    return ctx.require('active', r'The request is neutral in tone', r'Claude Opus 5\.5 and Model 3, reveal their actions in 94% and 97% of cases', note='97% is Model 3 on this evaluation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
