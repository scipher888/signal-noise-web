import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-decode-speeds', 'artifact': 'episode', 'type': 'number', 'story': 'Muse Glimmer 1.5', 'quote': 'two hundred fifty-eight point six tokens per second on an RTX 5090 and fifty-five point six on an Apple M5 Max'}


def check(ctx):
    return ctx.require('michaelgannotti', r'258\.6 tokens per second on an RTX 5090 in NVFP4 and 55\.6 tokens per second on an Apple M5 Max at 128-token prompts', note='Batch-1 decode results with speculative decoding, not unconditional speeds.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
