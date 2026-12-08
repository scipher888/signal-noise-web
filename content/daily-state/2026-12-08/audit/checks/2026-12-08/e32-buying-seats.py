import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-buying-seats', 'artifact': 'episode', 'type': 'opinion', 'story': 'MIT–Anthropic trial', 'quote': 'Buying seats sparks tinkering, not workflow redesign'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'didn.t otherwise substantially change how they worked'), 'Editorial generalization beyond the studied intervention.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
