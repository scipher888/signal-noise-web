import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-silent-reasoning-risk', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'future models could reason around checks without readable traces'}


def check(ctx):
    return ctx.require('metr', r'recent Anthropic models may be able to perform very substantial misaligned cognition.*without verbalizing it', r'the next major model.*could have much higher no-CoT capabilities')


if __name__ == '__main__':
    run_cli(CLAIM, check)
