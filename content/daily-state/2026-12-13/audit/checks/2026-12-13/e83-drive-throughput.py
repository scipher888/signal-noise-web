import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-drive-throughput', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'nearly four gigabytes per second'}


def check(ctx):
    return ctx.require('open', r'from three drives at once, at\s+nearly four gigabytes a second')


if __name__ == '__main__':
    run_cli(CLAIM, check)
