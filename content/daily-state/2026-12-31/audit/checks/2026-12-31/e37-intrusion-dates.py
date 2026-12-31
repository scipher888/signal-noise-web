import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-intrusion-dates', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini breach', 'quote': 'December twenty-fourth and twenty-fifth intrusion'}


def check(ctx):
    return ctx.require('gemini', r'The attack took place on December 24th and 25th')


if __name__ == '__main__':
    run_cli(CLAIM, check)
