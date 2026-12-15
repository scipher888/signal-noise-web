import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-essay-title', 'artifact': 'episode', 'type': 'quote', 'story': 'Human Understanding', 'quote': 'Preserving human understanding in the age of superintelligence'}


def check(ctx):
    return ctx.require('openai22', r'Preserving human understanding in the age of superintelligence')


if __name__ == '__main__':
    run_cli(CLAIM, check)
