import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-rising-within-tier', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic Model Seven', 'quote': 'warned misalignment risk has climbed within the low tier'}


def check(ctx):
    return ctx.require('anthropic', r'catastrophic risk from misalignment is “low” but has increased since August', r'we rated it “low” as a precaution')


if __name__ == '__main__':
    run_cli(CLAIM, check)
