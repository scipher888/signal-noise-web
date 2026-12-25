import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-end-use-condition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'wherever end-use questions arise'}


def check(ctx):
    return ctx.require('nvidia', r'Huang said of chips wherever end-use questions exist')


if __name__ == '__main__':
    run_cli(CLAIM, check)
