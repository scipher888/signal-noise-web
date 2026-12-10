import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-rented-capacity', 'artifact': 'episode', 'type': 'attribution', 'story': 'Campus impacts', 'quote': 'OpenAI mostly rented capacity'}


def check(ctx):
    return ctx.require('openai', r'we.ve rented capacity rather than built our own')


if __name__ == '__main__':
    run_cli(CLAIM, check)
