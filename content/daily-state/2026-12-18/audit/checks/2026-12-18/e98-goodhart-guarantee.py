import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-goodhart-guarantee', 'artifact': 'episode', 'type': 'opinion', 'story': 'Benchmark audit', 'quote': "Once benchmark tasks turn into seven-figure procurement scorecards, Goodhart's Law guarantees that models and harnesses will overfit to quirks in the grader"}


def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'quarterly lab contracts routinely hitting seven figures'), 'Contract amounts do not establish procurement scorecard values or a guarantee of overfitting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
