import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-project-comparator', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Claude Code trial', 'quote': 'researchers started 14 percent more empirical projects'}


def check(ctx):
    return ctx.require('anthropic', r'Treated participants started 14% more empirical projects than control participants')


if __name__ == '__main__':
    run_cli(CLAIM, check)
