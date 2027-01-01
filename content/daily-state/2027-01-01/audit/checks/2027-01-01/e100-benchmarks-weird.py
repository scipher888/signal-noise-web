import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-benchmarks-weird', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok five', 'quote': 'the benchmarks look weird'}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'benchmarks are a bit weird'), 'Subjective judgment, even though Lambert expressed it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
