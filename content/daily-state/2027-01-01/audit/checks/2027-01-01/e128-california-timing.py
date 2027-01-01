import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-california-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'River one', 'quote': "just as California's S B one thousand takes effect"}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'the post claims that starting January 1, 2027'), 'A Reddit recap is not authoritative evidence of the statutory effective date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
