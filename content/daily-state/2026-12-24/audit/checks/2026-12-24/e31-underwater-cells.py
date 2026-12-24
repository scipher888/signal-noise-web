import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-underwater-cells', 'artifact': 'episode', 'type': 'number', 'story': 'GPT-Ada showcase', 'quote': 'nine million underwater fluid cells'}


def check(ctx):
    return ctx.require('openai', r'simulated underwater currents across 9 million grid cells')


if __name__ == '__main__':
    run_cli(CLAIM, check)
