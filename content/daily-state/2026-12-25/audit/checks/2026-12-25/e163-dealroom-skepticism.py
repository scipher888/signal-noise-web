import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e163-dealroom-skepticism', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI capability index', 'quote': "Dealroom's skepticism wins cleanly"}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'not independently verified proof'), 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
