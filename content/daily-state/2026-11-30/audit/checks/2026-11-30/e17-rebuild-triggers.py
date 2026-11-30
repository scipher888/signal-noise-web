import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-rebuild-triggers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'When the cache cools or context nears ninety percent'}


def check(ctx):
    return ctx.require('bottega', r'when the request would pass 90% of the context, or when the cache has\s+expired')


if __name__ == '__main__':
    run_cli(CLAIM, check)
