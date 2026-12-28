import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-one-staffer', 'artifact': 'episode', 'type': 'number', 'story': 'Graczyk oversight clash', 'quote': "one staffer's tweets"}


def check(ctx):
    return ctx.require('miles_brundage', r'Some random Ant.s tweets are not in the top 1000 criticisms of Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
