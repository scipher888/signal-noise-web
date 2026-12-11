import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-precautionary-rating', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'rating it low as a precaution'}


def check(ctx):
    return ctx.require('anthropic', r'we rated it “low” as a precaution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
