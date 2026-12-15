import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-hidden-traces', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'three models lacked exposed chain-of-thought'}


def check(ctx):
    return ctx.require('silent', r'No exposed CoT for three of the five models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
