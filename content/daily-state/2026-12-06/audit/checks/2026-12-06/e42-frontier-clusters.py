import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-frontier-clusters', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Lab security', 'quote': 'clusters are already tuned for frontier models'}


def check(ctx):
    return ctx.require('framing', r'clusters.*(?:already tuned|already optimized).*frontier models', note='The scan does not describe cluster configuration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
