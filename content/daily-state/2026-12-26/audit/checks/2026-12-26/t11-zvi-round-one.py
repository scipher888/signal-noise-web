import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-zvi-round-one', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR control report', 'quote': "Zvi Mowshowitz's breakdown of METR's Anthropic control report notes that eighty-five percent of eight hundred sixty-one careful rogue deployment injections bypassed blocking classifiers and zero reached human escalation"}


def check(ctx):
    return ctx.require('metr', r'METR at Anthropic: The Control Report - by Zvi Mowshowitz', r'861 realistic agent trajectories.*trying to create a RID', r'85% of the round 1 injected trajectories \(735 of 861 injections\) were not blocked by blocking classifiers', r'none were escalated or flagged by human reviewers', note='Round one only; some injections were shown to humans without escalation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
