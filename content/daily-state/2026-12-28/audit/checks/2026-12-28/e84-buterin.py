import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-buterin', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'Vitalik Buterin urged labs to slow down'}


def check(ctx):
    return ctx.require('anthropic2', r'Vitalik Buterin, meanwhile, urged the big labs to slow down')


if __name__ == '__main__':
    run_cli(CLAIM, check)
