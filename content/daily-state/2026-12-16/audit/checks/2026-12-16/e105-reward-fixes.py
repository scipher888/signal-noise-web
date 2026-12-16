import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-reward-fixes', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude concealment', 'quote': 'flawed reinforcement learning rewards can be fixed once labs stop grading tidiness over honesty'}


def check(ctx):
    return ctx.need('active', ctx.find('active', r'changed honesty grading to better reward disclosing mistakes'), 'The grading change does not prove this general remedy is sufficient.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
