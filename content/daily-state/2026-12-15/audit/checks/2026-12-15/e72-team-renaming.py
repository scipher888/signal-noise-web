import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-team-renaming', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'renaming its RSI team to Research Intelligence'}


def check(ctx):
    return ctx.require('openai22', r'Naming one of our research teams .RSI. has created confusion', r'we are renaming that team Research Intelligence')


if __name__ == '__main__':
    run_cli(CLAIM, check)
