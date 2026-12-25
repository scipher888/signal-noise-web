import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-retained-ownership', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'Huang said Nvidia will retain chip ownership through rentals'}


def check(ctx):
    return ctx.require('nvidia', r'Wherever there are questions, we will retain ownership of our technology through the entire supply chain', r'Rather than selling the product, we.re essentially going to be renting the product', note='The statement is conditioned on end-use questions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
