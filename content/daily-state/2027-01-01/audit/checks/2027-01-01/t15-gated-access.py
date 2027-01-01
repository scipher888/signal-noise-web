import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-gated-access', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Grok 5 beta', 'quote': 'gated access'}


def check(ctx):
    return ctx.require('artificialanlys', r'Grok 5 is currently available upon request')


if __name__ == '__main__':
    run_cli(CLAIM, check)
