import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-margin-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Requesty benchmark', 'quote': 'paying thirteen cents per solved task by letting a cheap model iterate through real build and test commands steadily erodes the margin for expensive flagship calls'}


def check(ctx):
    return ctx.need('deepseek', ctx.find('deepseek', r'\$0\.13 per solved task'), 'A cost observation does not establish a market-margin trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
