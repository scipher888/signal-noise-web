import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e137-code-inspection', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra usage limits', 'quote': 'code can be inspected and debugged'}


def check(ctx):
    return ctx.require('simonw', r'(?:C\+\+|rendering) code.*(?:inspect|read).*debug|(?:inspect|read).*debug.*(?:C\+\+|rendering) code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
