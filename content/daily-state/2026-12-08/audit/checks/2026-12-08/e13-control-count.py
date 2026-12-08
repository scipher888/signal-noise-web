import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-control-count', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'five hundred sixty controls'}


def check(ctx):
    return ctx.require('anthropic', r'560 to a control group')


if __name__ == '__main__':
    run_cli(CLAIM, check)
