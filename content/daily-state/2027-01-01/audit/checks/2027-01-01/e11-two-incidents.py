import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-two-incidents', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic privacy', 'quote': 'two privacy incidents'}


def check(ctx):
    return ctx.require('anthropicai', r'we disclosed two privacy incidents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
