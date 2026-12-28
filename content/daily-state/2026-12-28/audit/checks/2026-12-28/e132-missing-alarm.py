import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-missing-alarm', 'artifact': 'episode', 'type': 'opinion', 'story': 'Graczyk oversight clash', 'quote': 'dismissing the backlash misses why people are alarmed'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Gary Marcus called the post .disturbing'), 'Interpretation of public reaction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
