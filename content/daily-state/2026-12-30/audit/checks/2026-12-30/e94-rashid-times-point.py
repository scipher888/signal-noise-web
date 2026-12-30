import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-rashid-times-point', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "Rashid's point that the Times named no Muslim scholar"}


def check(ctx):
    return ctx.require('wallyrashid', r'The NY Times reported that in April', r'The article does not mention any Muslim scholar')


if __name__ == '__main__':
    run_cli(CLAIM, check)
