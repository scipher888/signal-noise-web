import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't23-coding-exemption', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic pretraining policy', 'quote': 'without halting general coding'}


def check(ctx):
    return ctx.require('anthropic', r'(?:general|ordinary) coding.*(?:still be allowed|not be blocked)|(?:still allow|not block) (?:general|ordinary) coding')


if __name__ == '__main__':
    run_cli(CLAIM, check)
