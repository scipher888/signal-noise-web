import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-wait-experiment', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'began testing a fourteen-day wait before using new models for capabilities research'}


def check(ctx):
    return ctx.require('anthropic', r'We’re also experimenting with a 14-day waiting period before we use new frontier models for capabilities research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
