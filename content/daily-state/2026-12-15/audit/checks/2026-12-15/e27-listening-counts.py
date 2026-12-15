import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-listening-counts', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'even while listening'}


def check(ctx):
    return ctx.require('openai', r'usage limits when taking an action or while it.s listening')


if __name__ == '__main__':
    run_cli(CLAIM, check)
