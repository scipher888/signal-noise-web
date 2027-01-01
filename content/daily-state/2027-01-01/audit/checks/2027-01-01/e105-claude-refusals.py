import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e105-claude-refusals', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok five', 'quote': 'tasks Claude refused'}


def check(ctx):
    return ctx.require('spacexsi2', r'Would it still win if we dropped the four tasks Claude refused\?')


if __name__ == '__main__':
    run_cli(CLAIM, check)
