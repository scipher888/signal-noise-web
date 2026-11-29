import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-rl-endpoint', 'artifact': 'episode', 'type': 'number', 'story': 'AISI monitor study', 'quote': '20.8 percent after 21,800 runs'}


def check(ctx):
    return ctx.require('uk2', r'(?:20\.8%.*21,?800 runs|21,?800 runs.*20\.8%)', note='The RL endpoint alone does not identify its run count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
