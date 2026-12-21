import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-security-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'EIM1 incident', 'quote': 'That is classic security failure'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'did not flag these behaviors for human review'), 'Classification is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
