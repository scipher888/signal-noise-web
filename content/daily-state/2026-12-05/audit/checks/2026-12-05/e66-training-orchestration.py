import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-training-orchestration', 'artifact': 'episode', 'type': 'opinion', 'story': 'Frontier AI yardsticks', 'quote': 'AI progress is shifting away from brute scale toward how every stage of training is orchestrated'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'algorithmic progress has been swift, and has dominated the growth in model capabilities'), 'Editorial synthesis broader than the measurement in any one source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
