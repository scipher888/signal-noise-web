import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-open-weights-date', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'an open-weights release on Hugging Face in January 2027'}


def check(ctx):
    return ctx.require('mistral', r'will be released with open weights on Hugging Face in January 2027')


if __name__ == '__main__':
    run_cli(CLAIM, check)
