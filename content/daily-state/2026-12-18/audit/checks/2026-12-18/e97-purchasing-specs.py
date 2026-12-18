import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-purchasing-specs', 'artifact': 'episode', 'type': 'opinion', 'story': 'Benchmark audit', 'quote': 'buyers should stop treating composite leaderboards as purchasing specs'}


def check(ctx):
    return ctx.need('gpt63', ctx.find('gpt63', r'You should never rely on a single third-party benchmark score for decision making'), 'Prescriptive judgment, not a factual test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
