import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-credibility-crisis', 'artifact': 'episode', 'type': 'opinion', 'story': 'Umber Finch', 'quote': 'turns a misstep into a credibility crisis'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'this code was broader than the test required'), 'Credibility crisis is an editorial assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
