import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-benchmark-methods', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepSeek Flash', 'quote': "DeepSeek's headline scores rely on the Claude Code harness and an eighty-two-task offline OSWorld subset"}


def check(ctx):
    return ctx.require('deepseek', r'coding agent scores for v4\.1-flash-1214 were obtained using the Claude Code harness; OSWorld V2\.1 scores marked with \* are evaluated on the official offline subset \(82 tasks without internet access\)', note='Separate qualifications: the harness for coding scores and the subset for OSWorld.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
