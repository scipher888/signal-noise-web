import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-pushback', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'his review highlights sharp pushback'}


def check(ctx):
    return ctx.require('simonw', r'25 Fields Medalists signed A Severe Misalignment of AI in Mathematics')


if __name__ == '__main__':
    run_cli(CLAIM, check)
