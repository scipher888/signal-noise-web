import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-jumperz-accusation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'jumperz urged canceling Claude, accusing Anthropic of building on collective knowledge and shredding millions of books before gating research'}


def check(ctx):
    return ctx.require('jumperz', r'@jumperz: cancel Claude', r'built their business on humanity.s collective knowledge, shredded millions of books.*decide who gets to advance AI', note='Verifies the attribution, not the allegation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
