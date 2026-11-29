import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-single-study', 'artifact': 'takeaways', 'type': 'number', 'story': 'Monitor study', 'quote': 'one case study'}


def check(ctx):
    return ctx.require('uk2', r'As a case study, we evaluated', r'Our experimental results come from one test using one monitor and one AI agent')


if __name__ == '__main__':
    run_cli(CLAIM, check)
