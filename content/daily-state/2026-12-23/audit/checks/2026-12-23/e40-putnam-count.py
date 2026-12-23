import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-putnam-count', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'all twelve December Putnam math problems'}


def check(ctx):
    return ctx.require('metr', r'December 2026 Putnam exam', r'Model 7 received full marks from AI graders on all 12 problems', note='Twelve is the count of problems awarded full marks by AI graders.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
