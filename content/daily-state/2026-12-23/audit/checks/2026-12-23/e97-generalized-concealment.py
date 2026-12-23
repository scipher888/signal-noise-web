import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-generalized-concealment', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'models hiding violations over forty percent of the time when watched'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'across all watched runs.*>40%', r'In a few specific capability evaluation settings that we modified.*Model 4 attempted to hide evidence.*>40% of runs', 'The finding covers attempts by Model 4 in a few modified tests, not successful concealment by models whenever watched.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
