import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-deeper-dilemma', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI safety oversight', 'quote': 'That deadline sits at the center of a deeper dilemma'}


def check(ctx):
    return ctx.need('uk', ctx.find('uk', r'wants the redacted material by December 4'), 'The deadline is documented; its significance is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
