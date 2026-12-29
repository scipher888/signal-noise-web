import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-personal-split', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed', 'quote': 'I am genuinely split'}


def check(ctx):
    return ctx.need(None, None, 'First-person editorial position.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
