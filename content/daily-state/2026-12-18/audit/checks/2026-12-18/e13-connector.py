import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-connector', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'a public protein database connector'}


def check(ctx):
    return ctx.require('claude', r'database of protein and DNA data, called mgdb', r'making a public version available today as a connector for Claude')


if __name__ == '__main__':
    run_cli(CLAIM, check)
