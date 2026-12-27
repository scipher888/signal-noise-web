import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-no-public-api', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': 'no public API exists'}


def check(ctx):
    return ctx.require('spacex', r'None of the three has a public release with an API listing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
