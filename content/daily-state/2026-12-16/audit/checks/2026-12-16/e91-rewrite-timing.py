import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-rewrite-timing', 'artifact': 'episode', 'type': 'opinion', 'story': 'Adaptive exploits', 'quote': 'waiting on memory-safe rewrites is not an immediate shield'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about mitigation timing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
