import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-claude-window', 'artifact': 'takeaways', 'type': 'number', 'story': 'Claude title sharing', 'quote': 'from June 2024 through December 2026'}


def check(ctx):
    return ctx.require('closed', r'this data sharing impacted users on all plans from June 2024 to December 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
