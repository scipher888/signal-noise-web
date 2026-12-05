import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-bpb-improvement-ceiling', 'artifact': 'episode', 'type': 'comparison', 'story': 'Atlantic-CC', 'quote': 'up to twelve point nine percent lower bits per byte on models up to two point nine billion parameters'}


def check(ctx):
    return ctx.require('atlantic', r'up to 12\.9% lower bits per byte.*(?:up to )?2\.9\s*B(?:illion)?(?:-parameter| parameters)', note='The framing lists model sizes, but does not supply this BPB maximum.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
