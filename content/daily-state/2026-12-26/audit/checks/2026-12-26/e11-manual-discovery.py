import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-manual-discovery', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude protein data', 'quote': 'manual spot checks uncovered the deletions'}


def check(ctx):
    return ctx.require('opus2', r'team discovered the changes only after manually inspecting individual samples')


if __name__ == '__main__':
    run_cli(CLAIM, check)
