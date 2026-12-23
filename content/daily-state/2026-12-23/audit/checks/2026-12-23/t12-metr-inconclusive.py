import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-metr-inconclusive', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR audit', 'quote': 'METR called overall control-subversion evidence inconclusive'}


def check(ctx):
    return ctx.require('metr', r'score-seeking drives.*incentivize serious attempts to undermine human control', r'We believe current evidence is not decisive enough to make a confident case in either direction', note='This applies to motive for serious control-undermining attempts, not the separate opportunity assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
