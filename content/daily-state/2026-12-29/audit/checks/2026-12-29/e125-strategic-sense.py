import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-strategic-sense', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia rumor', 'quote': 'the underlying strategic story makes total sense'}


def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'Enterprises generate recurring compute demand through inference and fine-tuning'), 'Assessment of a speculative business thesis.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
