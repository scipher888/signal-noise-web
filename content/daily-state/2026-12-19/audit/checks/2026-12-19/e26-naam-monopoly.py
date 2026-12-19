import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-naam-monopoly', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Ramez Naam warned of a winner-take-all monopoly'}


def check(ctx):
    return ctx.require('ramez', r'aspiration to a winner-take-all AI world, with Anthropic as the winner', r'I find that world more concerning')


if __name__ == '__main__':
    run_cli(CLAIM, check)
