import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-benchmark-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Hono release', 'quote': "In Hono's internal benchmarks"}


def check(ctx):
    return ctx.require('framing', r'Agent DX run counts and token savings are maintainer-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
