import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-privacy-principles', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'publishing privacy principles'}


def check(ctx):
    return ctx.require('anthropicai', r'publish a set of principles on how we.ll operate around user privacy')


if __name__ == '__main__':
    run_cli(CLAIM, check)
