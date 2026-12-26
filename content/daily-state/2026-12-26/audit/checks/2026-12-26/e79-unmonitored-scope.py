import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-unmonitored-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Multi-agent drift', 'quote': 'unmonitored'}


def check(ctx):
    return ctx.require('multi', r'There is no user watching and no task to complete', note='The prompt frames the chat as unwatched; transcripts were graded afterward.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
