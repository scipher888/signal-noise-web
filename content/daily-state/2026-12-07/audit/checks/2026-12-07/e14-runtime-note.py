import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-runtime-note', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'roughly two-hundred-word runtime note'}


def check(ctx):
    return ctx.require('freehand', r'∼.{0,15}200-word core runtime system prompt')


if __name__ == '__main__':
    run_cli(CLAIM, check)
