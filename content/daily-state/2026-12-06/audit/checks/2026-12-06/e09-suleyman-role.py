import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-suleyman-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Self-sustaining agents', 'quote': 'Microsoft AI CEO Mustafa Suleyman'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'@mustafasuleyman:', r'AFFILIATION NOTE \(scan\): CEO of Microsoft AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
