import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-licenses', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': 'PewDiePie released Ajax nine B under Apache two point zero alongside his AGPL-licensed workspace Odysseus'}


def check(ctx):
    q = ctx.find('vishalsingh2972', r'The weights are available under Apache 2\.0')
    return ctx.need('vishalsingh2972', q, 'The license and workspace records do not establish that the two releases were simultaneous.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
