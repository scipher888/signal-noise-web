import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-knowledge-weakness', 'artifact': 'episode', 'type': 'attribution', 'story': 'Muse Glimmer 1.5', 'quote': 'Artificial Analysis flags weak factual knowledge'}


def check(ctx):
    return ctx.require('artificialanlys2', r'Knowledge is the main weakness', r'AA-Omniscience accuracy falls from 28% to 21%, among the lowest')


if __name__ == '__main__':
    run_cli(CLAIM, check)
