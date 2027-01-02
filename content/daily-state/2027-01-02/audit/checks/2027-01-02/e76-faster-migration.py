import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-faster-migration', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review', 'quote': 'faster post-quantum migration'}


def check(ctx):
    return ctx.require('simonw', r'should be migrated to PQC on an accelerated timeline')


if __name__ == '__main__':
    run_cli(CLAIM, check)
