import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-trivia-tradeoff', 'artifact': 'episode', 'type': 'opinion', 'story': 'Muse Glimmer 1.5', 'quote': 'its weak trivia recall is an acceptable trade for a local coding specialist'}


def check(ctx):
    return ctx.need('artificialanlys2', ctx.find('artificialanlys2', r'Knowledge is the main weakness'), 'Acceptability depends on the intended use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
