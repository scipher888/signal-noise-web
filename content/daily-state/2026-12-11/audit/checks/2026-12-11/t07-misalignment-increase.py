import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-misalignment-increase', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Anthropic Model Seven', 'quote': 'misalignment risk has climbed'}


def check(ctx):
    return ctx.require('anthropic', r'catastrophic risk from misalignment is “low” but has increased since August')


if __name__ == '__main__':
    run_cli(CLAIM, check)
