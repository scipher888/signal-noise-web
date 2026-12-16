import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-october-agents', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'roughly forty-three thousand concurrent agents in October'}


def check(ctx):
    return ctx.require('anthropic', r'October 2026, our most-used internal agent platform had about 43,000 agents running at any one time')


if __name__ == '__main__':
    run_cli(CLAIM, check)
