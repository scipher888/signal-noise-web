import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-idea-quality-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Astra usage limits', 'quote': 'not all industry ideas are good'}


def check(ctx):
    return ctx.need('emollick', ctx.find('emollick', r'Not all are good, but it can inspire'), 'The attribution is checkable; the quality judgment is subjective.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
