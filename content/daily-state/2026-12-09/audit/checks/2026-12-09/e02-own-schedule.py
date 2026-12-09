import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-own-schedule', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Shared AI Agents', 'quote': 'on its own schedule'}


def check(ctx):
    return ctx.require('langchain', r'A proactive agent schedules its own runs to keep making progress toward its goal')


if __name__ == '__main__':
    run_cli(CLAIM, check)
