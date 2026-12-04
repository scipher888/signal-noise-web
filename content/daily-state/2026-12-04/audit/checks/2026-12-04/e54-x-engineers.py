import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-x-engineers', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'engineers on X quickly asked two pointed questions'}


def check(ctx):
    return ctx.need('mistralai', ctx.find('mistralai', r'did the fixed front rails get checked against a full FE solver run'), 'The replies show the questions, but not the commenters’ occupations or elapsed time.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
