import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-production-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Benchmark audit', 'quote': 'software teams inspect production logs instead of trusting synthetic load tests'}


def check(ctx):
    return ctx.need(None, None, 'Industry-practice analogy; no supplied source establishes the substitution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
