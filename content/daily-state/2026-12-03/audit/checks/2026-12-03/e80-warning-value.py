import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-warning-value', 'artifact': 'episode', 'type': 'opinion', 'story': 'Post-quantum audit tool', 'quote': 'Its central technical warning cuts straight through the guesswork'}


def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'The #1 trap engineers miss'), 'How much guesswork the warning removes is subjective.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
