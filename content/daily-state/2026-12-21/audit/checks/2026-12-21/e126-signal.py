import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-signal', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini commentary', 'quote': 'the real signal sits one layer below the headline'}


def check(ctx):
    return ctx.need(None, None, 'Editorial metaphor.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
