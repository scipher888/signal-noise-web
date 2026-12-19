import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-decline-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'it declines fifty-one percent of questions'}


def check(ctx):
    return ctx.require('artificialanlys2', r'It declines to answer 51% of questions', note='This rate is for AA-Omniscience.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
