import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-no-organizational-edge', 'artifact': 'episode', 'type': 'attribution', 'story': 'Multiplayer AI', 'quote': 'Mollick writes that giving ten thousand employees ten thousand private AI accounts yields no organizational edge'}


def check(ctx):
    return ctx.require('mollick', r'a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts', r'There is no organizational advantage')


if __name__ == '__main__':
    run_cli(CLAIM, check)
