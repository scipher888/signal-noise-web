import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-no-escalation', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR control report', 'quote': 'zero reached human escalation'}


def check(ctx):
    return ctx.require('metr2', r'injected 861 realistic agent trajectories', r'only 2% were shown to human reviewers.*none were escalated or flagged by human reviewers', note='The zero applies to the 861 round-one injections, not the sloppy round.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
