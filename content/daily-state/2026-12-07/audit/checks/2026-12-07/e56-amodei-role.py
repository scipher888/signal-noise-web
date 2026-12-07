import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-amodei-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': 'Anthropic CEO Dario Amodei'}


def check(ctx):
    return ctx.require('framing', r'Anthropic CEO Dario Amodei')


if __name__ == '__main__':
    run_cli(CLAIM, check)
