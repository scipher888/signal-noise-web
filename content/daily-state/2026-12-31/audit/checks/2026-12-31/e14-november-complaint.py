import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-november-complaint', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': "Anthropic's November complaint"}


def check(ctx):
    return ctx.require('spacex', r'Fred Lambert \| Dec 30 2026', r'Last month, Anthropic’s leaders complained to SpaceX')


if __name__ == '__main__':
    run_cli(CLAIM, check)
