import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-books-allegation', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic pretraining restrictions', 'quote': 'shredding millions of books before gating research'}


def check(ctx):
    q = ctx.find('jumperz', r'shredded millions of books.*now want to decide who gets to advance AI')
    if q and ctx.art_has(r'accusing Anthropic of building on collective knowledge and shredding millions of books before gating research'):
        return ctx.ok('jumperz', q, 'Millions is the attributed allegation, not an independently verified count.')
    return ctx.need('jumperz', q, 'The post does not verify the allegation as fact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
