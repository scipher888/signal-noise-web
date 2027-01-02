import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-verbatim-titles', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Closed AI harnesses', 'quote': 'titles can quote prompts verbatim'}


def check(ctx):
    return ctx.require('closed', r'chat titles are often.*they can also quote prompts word-for-word')


if __name__ == '__main__':
    run_cli(CLAIM, check)
