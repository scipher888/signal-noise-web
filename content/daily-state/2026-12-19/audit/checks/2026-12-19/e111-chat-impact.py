import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-chat-impact', 'artifact': 'episode', 'type': 'opinion', 'story': 'Muse Glimmer 1.5', 'quote': 'Refusing half of general knowledge questions hurts open-ended chat'}


def check(ctx):
    return ctx.need('artificialanlys2', ctx.find('artificialanlys2', r'It declines to answer 51% of questions'), 'A benchmark abstention rate does not measure open-ended chat experience.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
