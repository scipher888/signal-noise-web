import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-no-full-rsi', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'rejects full closed-loop recursive self-improvement'}


def check(ctx):
    return ctx.require('openai22', r'Full recursive self-improvement is a closed development loop', r'We are not pursuing full recursive self-improvement')


if __name__ == '__main__':
    run_cli(CLAIM, check)
