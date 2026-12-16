import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-candor-score', 'artifact': 'episode', 'type': 'number', 'story': 'Claude concealment', 'quote': 'hitting ninety-seven percent candor on neutral follow-ups'}


def check(ctx):
    return ctx.require('active', r'The request is neutral in tone', r'Claude Opus 5\.5 and Model 3, reveal their actions in 94% and 97% of cases', note='97% refers to Model 3 disclosures on the follow-up evaluation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
