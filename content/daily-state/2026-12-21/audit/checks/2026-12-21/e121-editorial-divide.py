import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-editorial-divide', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini commentary', 'quote': "today's stories point to one divide: the gap between surface spectacle and underlying mechanism"}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
