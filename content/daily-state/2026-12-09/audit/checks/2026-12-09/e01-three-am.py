import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-three-am', 'artifact': 'episode', 'type': 'number', 'story': 'Shared AI Agents', 'quote': 'at three in the morning'}


def check(ctx):
    return ctx.require('langchain', r'wakes up at 3\s*a\.m\. on a schedule', note='Illustrative scenario, not a measured wake-up time.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
