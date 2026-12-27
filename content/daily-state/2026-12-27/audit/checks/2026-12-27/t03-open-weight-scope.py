import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-open-weight-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Open-model frontier gap', 'quote': 'open models under 40 billion parameters'}


def check(ctx):
    return ctx.require('open', r'Epoch-tested open-weight models with fewer than 40 billion parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)
