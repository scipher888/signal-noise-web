import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-aspirational-pledge', 'artifact': 'episode', 'type': 'opinion', 'story': 'Human Understanding', 'quote': 'promises to accept slower progress stay aspirational'}


def check(ctx):
    return ctx.need('openai22', ctx.find('openai22', r'We should be willing to accept slower progress'), 'Whether the commitment is merely aspirational is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
