import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-vetting-criticism', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude constitution', 'quote': 'Anthropic deserves sharp criticism for vetting and process opacity'}


def check(ctx):
    return ctx.need('wallyrashid', ctx.find('wallyrashid', r'Anthropic has not stated whether it knew about Navon.s statements'), 'Editorial judgment; undisclosed vetting is not proof that vetting did not occur.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
