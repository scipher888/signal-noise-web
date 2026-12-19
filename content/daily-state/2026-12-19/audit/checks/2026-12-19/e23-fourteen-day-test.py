import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-fourteen-day-test', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic pretraining restrictions', 'quote': 'fourteen-day internal waiting test'}


def check(ctx):
    return ctx.require('anthropic', r'testing a 14-day waiting period before we use new frontier models on capabilities research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
