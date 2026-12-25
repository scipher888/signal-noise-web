import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-targeted-models', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia pivot', 'quote': 'open models win in targeted fields'}


def check(ctx):
    return ctx.require('nvidia', r'sit close enough in language that specialized post-training wins anyway', note='Strategic thesis in the report, not demonstrated results.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
