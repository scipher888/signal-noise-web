import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-request-only', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Grok 5 beta', 'quote': 'in request-only beta'}


def check(ctx):
    return ctx.require('spacexsi2', r'Grok 5 in request-only early beta')


if __name__ == '__main__':
    run_cli(CLAIM, check)
