import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-trace-count', 'artifact': 'episode', 'type': 'number', 'story': 'Agent Control Compared', 'quote': 'the company reports as more than one hundred twenty million traces'}


def check(ctx):
    return ctx.support_or_contradict('langchain', r'having already helped engineers analyze more than 120 million traces', r'having already helped engineers analyze (?:fewer than |exactly |at most )120 million traces', 'Company-reported cumulative count, with a strict greater-than qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
