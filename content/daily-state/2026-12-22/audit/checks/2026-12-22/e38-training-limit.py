import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-training-limit', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude release', 'quote': 'limiting pretraining knowledge in training'}


def check(ctx):
    return ctx.require('anthropic', r'both Opus 5\.6 and Sonnet 5\.6.{0,150}trained in ways that limit what they know about pretraining research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
