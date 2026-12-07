import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-cost-reduction', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Minimal agent harnesses', 'quote': 'at forty-nine percent lower cost'}


def check(ctx):
    return ctx.require('freehand', r'first-party harness.*all 11 settings, by 5\.1 points on average at 49% lower cost')


if __name__ == '__main__':
    run_cli(CLAIM, check)
