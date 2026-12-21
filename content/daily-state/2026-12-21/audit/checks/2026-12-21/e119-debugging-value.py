import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-debugging-value', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'Using frontier models to inspect open weights still helps with debugging and rapid experiments'}


def check(ctx):
    return ctx.need('o_lacombe', ctx.find('o_lacombe', r'Seeing SOTA models help debug, specialize, and push open weights further'), 'Anecdotal advocacy, not a measured general effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
