import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-andon-benchmark', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Self-sustaining agents', 'quote': 'a new Andon Labs benchmark'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'^This new Andon Labs benchmark is one to watch', note='The post calls it new; a reply names Andon Labs. Verify the linked benchmark to establish that both refer to the same evaluation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
