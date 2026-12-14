import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-audit-limits-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': 'Woodcock noted his own audit lacked a positive control and relied on author-supervised AI checks'}


def check(ctx):
    return ctx.require('ai', r'Authors:Jim Woodcock', r'Claude reassessed.*Google Gemini then reassessed', r'remains contract-shared and author-supervised rather than independent human replication', r'has no independently fixed material-positive control')


if __name__ == '__main__':
    run_cli(CLAIM, check)
