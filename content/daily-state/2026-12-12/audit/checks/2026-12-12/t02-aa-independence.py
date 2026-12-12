import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-aa-independence', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Astra benchmarks', 'quote': 'Independent Artificial Analysis testing'}


def check(ctx):
    return ctx.require('framing', r'Independent benchmarking report by Artificial Analysis')


if __name__ == '__main__':
    run_cli(CLAIM, check)
