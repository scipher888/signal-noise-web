import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-corporate-doctrine', 'artifact': 'episode', 'type': 'opinion', 'story': 'Graczyk oversight clash', 'quote': "Treating one researcher's deleted posts as corporate doctrine is weak analysis"}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Graczyk, for his part, says he speaks for himself'), 'Editorial assessment of the inference.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
