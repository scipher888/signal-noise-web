import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-assumptions-and-sign', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'Safdi cautioned that Claude slipped in unrequested assumptions and failed early sign checks until constrained by heavy adversarial test harnesses'}


def check(ctx):
    return ctx.require('anthropic', r'I had asked for neither, and the ceiling alone ruled out', r'about 20 failures, the worst being a crucial sign error', r'we spent most of the agent and human time in developing such harnesses')


if __name__ == '__main__':
    run_cli(CLAIM, check)
