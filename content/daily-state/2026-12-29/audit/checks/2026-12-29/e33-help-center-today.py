import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-help-center-today', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': "Anthropic's Help Center disclosure today detailed its scope and cleanup"}


def check(ctx):
    return ctx.require('anthropic', r'Removing a fraud prevention test from Claude \| Claude Help Center', r'Updated today', r'we.ve updated Claude Desktop.*fewer than 10%', r'we are deleting the information collected', note='Today is the Help Center snapshot’s relative update label.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
