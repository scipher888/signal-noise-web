import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-live-capture-chat', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'LiteLoaderCC noted its live capture saw 26 checks and found no chat reading'}


def check(ctx):
    return ctx.require('claude', r'LiteLoaderCC.*published a long report', r'In the one live session.*server asked for 26 checks', r'They found no query for chat text, although they could not decode every command', note='Supports an observation, not an exhaustive exclusion of chat reading.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
