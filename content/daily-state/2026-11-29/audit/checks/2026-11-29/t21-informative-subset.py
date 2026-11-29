import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't21-informative-subset', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'METR report request', 'quote': 'the most informative evidence'}


def check(ctx):
    return ctx.require('kalkisocial', r'the evidence we found most informative')


if __name__ == '__main__':
    run_cli(CLAIM, check)
