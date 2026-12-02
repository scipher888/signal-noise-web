import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-show-name', 'artifact': 'episode', 'type': 'attribution', 'story': 'Daily State of AI', 'quote': 'on the Daily State of AI'}


def check(ctx):
    return ctx.require('framing', r'\bDaily State of AI\b', note='The show name needs a source identification independent of the artifact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
