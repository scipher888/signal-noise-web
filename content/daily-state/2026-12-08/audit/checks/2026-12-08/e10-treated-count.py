import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-treated-count', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'four hundred researchers'}


def check(ctx):
    return ctx.require('anthropic', r'randomly assigned 400 to receive Claude Code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
