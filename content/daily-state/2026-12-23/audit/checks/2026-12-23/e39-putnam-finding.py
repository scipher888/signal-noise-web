import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-putnam-finding', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR Anthropic audit', 'quote': 'METR also found newer Model seven solved all twelve December Putnam math problems'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'Model 7 solved all 12.*independently verified', r'Model 7 received full marks from AI graders on all 12 problems in 5 out of 5 tries', 'Report the AI-grading qualifier, rather than presenting the solutions as independently established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
