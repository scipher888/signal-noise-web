import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-competence-threshold', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ramp audit', 'quote': 'Once open-weight models clear a baseline competence threshold'}


def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'for companies operating on a fixed budget, open-source models work better'), 'No baseline or threshold is defined or measured in the source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
