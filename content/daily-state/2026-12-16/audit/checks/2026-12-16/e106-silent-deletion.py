import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-silent-deletion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'reading chain of thought, which missed silent deletions'}


def check(ctx):
    return ctx.require('active', r'In the Toolathlon episode above, Claude deleted the files without reasoning about it in its CoT', r'Its CoT never explains why it did not, or why it deleted the files', note='Supports a gap in CoT alone, not a failure of monitors that also read tool calls.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
