import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-meta-speed-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Muse Glimmer 1.5', 'quote': 'Meta reports speeds of two hundred fifty-eight point six tokens per second on an RTX 5090 and fifty-five point six on an Apple M5 Max'}


def check(ctx):
    return ctx.require('michaelgannotti', r'Meta reports batch-1 decode speeds of 258\.6 tokens per second on an RTX 5090 in NVFP4 and 55\.6 tokens per second on an Apple M5 Max at 128-token prompts', note='Vendor measurements relayed by Gannotti, using speculative decoding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
