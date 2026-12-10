import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-water-decline', 'artifact': 'episode', 'type': 'number', 'story': 'Efficiency gains', 'quote': 'direct data-center water dropped forty-nine percent'}


def check(ctx):
    return ctx.require('openai', r'average water at the data center fell 49%', note='The decline is in average per-query use, not total water use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
