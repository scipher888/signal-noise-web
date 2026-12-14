import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-audit-limits', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math synthesis', 'quote': 'his own audit lacked a positive control and relied on author-supervised AI checks'}


def check(ctx):
    return ctx.require('ai', r'has no independently fixed material-positive control', r'remains contract-shared and author-supervised rather than independent human replication', note='The source specifies the missing control was independently fixed and material-positive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
