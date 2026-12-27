import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-skepticism-view', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok claims', 'quote': 'skepticism wins easily until a public API exists'}


def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Until one exists, a public score cannot be rechecked'), 'The API caveat is sourced; the verdict is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
