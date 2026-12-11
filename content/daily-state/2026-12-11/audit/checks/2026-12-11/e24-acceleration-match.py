import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-acceleration-match', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR review', 'quote': "That acceleration matches METR's eleven-week review of Anthropic's earlier internal models last month"}


def check(ctx):
    q = ctx.find('metr', r'R&D is accelerated primarily via AI assistance rather than fully autonomous contributions')
    return ctx.need('metr', q, 'Check what acceleration refers to; autonomous production improvements and benchmark trend acceleration are distinct measures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
