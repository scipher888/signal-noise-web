import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-mollick-caution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': 'Mollick cautioned that not all industry ideas are good'}


def check(ctx):
    return ctx.require('emollick', r'I had GPT-6\.3 Astra go through 1,012 NAICS industries', r'Not all are good, but it can inspire')


if __name__ == '__main__':
    run_cli(CLAIM, check)
