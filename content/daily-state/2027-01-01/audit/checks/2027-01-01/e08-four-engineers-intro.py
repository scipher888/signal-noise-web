import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-four-engineers-intro', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'built by four engineers'}


def check(ctx):
    return ctx.require('spacexsi2', r'River-1-Base, a 2\.66T open-weight MoE pretrained in 60 days by four engineers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
