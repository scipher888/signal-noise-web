import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-five-hour-limit', 'artifact': 'episode', 'type': 'number', 'story': 'API costs and quotas', 'quote': 'merged five-hour limits pitting image generation against coding'}


def check(ctx):
    return ctx.require('miem1enssm', r'My account got hit with the merged quota', r'image generation session ate 30% of my 5-hour limit', r'pit Chat, Image Gen, and Codex against each other in the same tiny bucket', note='One account’s experience, not a general product rollout.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
