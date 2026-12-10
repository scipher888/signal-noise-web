import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-headline-exclusions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Report exclusions', 'quote': 'The headline figures exclude API traffic, chip manufacturing, building data centers, and pretraining'}


def check(ctx):
    return ctx.require('openai', r'The headline numbers don.t include training \(for one recent flagship model, pretraining.*?\), API traffic, building data centers, or manufacturing chips')


if __name__ == '__main__':
    run_cli(CLAIM, check)
