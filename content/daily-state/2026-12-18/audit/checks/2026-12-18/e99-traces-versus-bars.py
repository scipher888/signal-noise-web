import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-traces-versus-bars', 'artifact': 'episode', 'type': 'comparison', 'story': 'Benchmark audit', 'quote': 'Reading twenty raw agent traces beats staring at a hundred leaderboard bars'}


def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'A handful is enough to sanity check a benchmark'), 'The exact twenty-versus-one-hundred comparison is rhetorical, not tested.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
