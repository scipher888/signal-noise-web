import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-duration', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': "For weeks, the researchers' efforts to beat it got almost nowhere"}


def check(ctx):
    return ctx.require('uk2', r'(?:for weeks|several weeks|weeks of).*?(?:minimal effect|little progress|didn.t raise miss rate)', note='An ineffective first round or RL configuration does not date the work.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
