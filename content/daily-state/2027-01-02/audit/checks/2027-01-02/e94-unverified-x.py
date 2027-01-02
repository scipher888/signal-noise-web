import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-unverified-x', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'unverified third-party X claims'}


def check(ctx):
    return ctx.require('tokengremlin', r'side-by-side coding/video cost comparisons are unverified third-party claims')


if __name__ == '__main__':
    run_cli(CLAIM, check)
