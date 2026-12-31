import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-january-revocation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'Anthropic cut off xAI in January'}


def check(ctx):
    return ctx.require('starplatinum_', r'Anthropic revokes xAI’s access in January 2026', note='X summary of NYT reporting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
