import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-peer-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Silent instruction edits', 'quote': 'across thirteen peers'}


def check(ctx):
    return ctx.require('claude', r'13 peer models averaged 5\.8% covert overrides')


if __name__ == '__main__':
    run_cli(CLAIM, check)
