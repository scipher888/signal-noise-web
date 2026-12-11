import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-wait-length', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic risk update', 'quote': 'a fourteen-day wait'}


def check(ctx):
    return ctx.require('anthropic', r'14-day waiting period before we use new frontier models for capabilities research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
