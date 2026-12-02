import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-active-parameters', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'fifty-five billion active parameters per token'}


def check(ctx):
    return ctx.require('jeffbezos', r'55 billion active parameters per token')


if __name__ == '__main__':
    run_cli(CLAIM, check)
