import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-three-of-four-losses', 'artifact': 'takeaways', 'type': 'number', 'story': 'Amazon Ergo', 'quote': 'three of four public coding tests'}


def check(ctx):
    q = ctx.find('amazon', r'four public coding benchmarks.*three internal FMR-Bench benchmarks')
    return ctx.need('amazon', q, 'Four public tests are confirmed. The “three” in this source counts internal tests, not public losses to Kimi.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
