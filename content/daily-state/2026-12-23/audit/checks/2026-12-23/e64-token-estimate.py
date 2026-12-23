import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-token-estimate', 'artifact': 'episode', 'type': 'number', 'story': 'Claude science backlash', 'quote': 'burning tens of billions of tokens'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'we measured.*tens of billions of tokens', r'I would guess we spent tens of billions of tokens developing this code', 'This is Safdi’s guess, not a measured total.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
