import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-google-2009', 'artifact': 'episode', 'type': 'comparison', 'story': 'Efficiency comparisons', 'quote': 'roughly matches a 2009 Google search'}


def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh.*?same as doing a Google search back in 2009')


if __name__ == '__main__':
    run_cli(CLAIM, check)
