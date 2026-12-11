import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-august-evidence', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'In August, it thought evidence pointed to very low misalignment risk'}


def check(ctx):
    return ctx.require('anthropic', r'catastrophic risk from misalignment', r'In August, we thought the evidence suggested “very low” risk')


if __name__ == '__main__':
    run_cli(CLAIM, check)
