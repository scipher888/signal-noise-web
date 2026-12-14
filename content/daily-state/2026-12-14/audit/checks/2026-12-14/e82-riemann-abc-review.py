import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-riemann-abc-review', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math synthesis', 'quote': 'the Riemann and abc claims remain unreviewed by peers'}


def check(ctx):
    return ctx.require('framing', r'Riemann and abc claims.*(?:not peer reviewed|not completed traditional peer review|unreviewed by peers)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
