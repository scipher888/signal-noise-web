import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-candidate-count', 'artifact': 'episode', 'type': 'number', 'story': 'Foldseek and Claude', 'quote': 'four of twenty-four tested candidates worked'}


def check(ctx):
    return ctx.require('steinegger', r'Anthropic tested 24 of them in its lab, and four cut DNA at the predicted sites', note='Worked here means cut DNA at the predicted sites.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
