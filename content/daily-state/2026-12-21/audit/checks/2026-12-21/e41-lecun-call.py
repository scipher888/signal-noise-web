import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-lecun-call', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'Yann LeCun called to declaude'}


def check(ctx):
    return ctx.require('unusual_whales', r'Yann LeCun: .Time to declaude', note='Attributed by the external account; no direct post supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
