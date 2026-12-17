import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-halt', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'the states ask a judge to halt training and release of new high-risk models until state-funded monitors certify safety'}


def check(ctx):
    q = ctx.find('swangentr', r'judge to stop the training and release of new high-risk AI until outside monitors say it.s safe')
    f = ctx.find('four', r'third-party funded by the states to certify that they are')
    return ctx.ok('swangentr', q, f) if q and f else ctx.need('swangentr', q, 'Verify training, release, and monitor funding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
