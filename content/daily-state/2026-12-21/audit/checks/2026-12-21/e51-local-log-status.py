import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-local-log-status', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeClaude backlash', 'quote': 'self-reported local logs'}


def check(ctx):
    return ctx.require('addysein2441', r'local JSONL logs', r'local JSONL log metrics are author-reported and not independently audited')


if __name__ == '__main__':
    run_cli(CLAIM, check)
