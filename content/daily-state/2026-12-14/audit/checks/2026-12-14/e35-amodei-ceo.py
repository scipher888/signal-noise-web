import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-amodei-ceo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'Anthropic CEO Dario Amodei'}


def check(ctx):
    return ctx.require('amodei', r'As our CEO, Dario Amodei, wrote')


if __name__ == '__main__':
    run_cli(CLAIM, check)
