import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e129-sb-effective-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': "California's S B one thousand takes effect"}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'California SB 1000: Analysis of California.s SB 1000 \(signed Sept 30, 2026\)'), 'Signing and taking effect are different; check the statute.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
