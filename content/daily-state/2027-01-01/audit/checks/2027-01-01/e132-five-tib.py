import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-five-tib', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'nearly five tebibytes of unaligned base weights'}


def check(ctx):
    return ctx.require('river', r'4\.96 TiB \(254-shard\) checkpoint export', r'River-1-Base is a pure base model', r'before instruction tuning or RL')


if __name__ == '__main__':
    run_cli(CLAIM, check)
