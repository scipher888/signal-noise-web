import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-open-weight-lead', 'artifact': 'episode', 'type': 'comparison', 'story': 'Mistral Discovery', 'quote': 'Mistral reported that its open-weight Mistral five Flash and Nano models lead open-weight peers on physics and math benchmarks'}


def check(ctx):
    return ctx.require('mistral', r'Mistral 5 Flash and Nano lead open-weight models on frontier physics and mathematics benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
