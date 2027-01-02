import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-kept-rows', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'ninety-eight percent of the five thousand three hundred sixty kept training rows'}


def check(ctx):
    return ctx.support_or_contradict('pewdiepie', r'98% of the 5,360 (?:retained|kept) training rows', r'98% of the 5,360 training rows', 'The 5,360 rows were the attempted set, not the retained set.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
