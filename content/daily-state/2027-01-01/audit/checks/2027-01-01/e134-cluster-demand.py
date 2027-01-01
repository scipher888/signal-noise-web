import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e134-cluster-demand', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': 'nearly five tebibytes of unaligned base weights still demand cluster hardware'}


def check(ctx):
    return ctx.need('river', ctx.find('river', r'4\.96 TiB \(254-shard\) checkpoint export'), 'Checkpoint size alone cannot prove a cluster is required under all inference configurations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
