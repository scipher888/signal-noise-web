import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-opus-start', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'starting with its next Opus model'}


def check(ctx):
    return ctx.require('anthropic', r'Starting with our next Opus model, we will block research on pretraining')


if __name__ == '__main__':
    run_cli(CLAIM, check)
