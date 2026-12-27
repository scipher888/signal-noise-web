import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-risk-and-frontier-lead', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open versus closed AI', 'quote': 'laughing off catastrophic scaling risks as science fiction ignores why frontier labs remain ahead'}


def check(ctx):
    return ctx.need('teortaxestex', ctx.find('teortaxestex', r'Huang got unironically vicious when ridiculing'), 'The link between risk views and the performance lead is an interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
