import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-egress-receipts', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'calling for egress guarantees and deletion receipts'}


def check(ctx):
    return ctx.require('chatgpt2', r'Disabling analytics should establish an invariant at the data egress boundary', r'Can you give each affected user a private receipt', r'send confirmation when deletion is verified')


if __name__ == '__main__':
    run_cli(CLAIM, check)
