import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-brundage-reputation', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'Miles Brundage noted Google is widely seen as having the strongest security among frontier labs'}


def check(ctx):
    return ctx.require('miles_brundage', r'@Miles_Brundage: Google is generally considered to have the best security among frontier AI companies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
