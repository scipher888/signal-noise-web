import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-four-in-sixty', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'Built by four engineers in sixty days'}


def check(ctx):
    return ctx.require('spacexsi2', r'River-1-Base, a 2\.66T open-weight MoE pretrained in 60 days by four engineers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
