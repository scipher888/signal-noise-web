import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-declaude-protests', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude release', 'quote': 'following weekend DeClaude protests'}


def check(ctx):
    return ctx.require('anthropic22', r'(?:weekend.{0,80}DeClaude|DeClaude.{0,80}weekend).{0,80}protest', note='General backlash does not establish a named weekend protest.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
