import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-risk-time', 'artifact': 'episode', 'type': 'comparison', 'story': 'Research telemetry', 'quote': 'staff risk-mitigation time nearly tripled'}


def check(ctx):
    return ctx.require('anthropic222', r'From January to October, staff time spent on risk mitigation nearly tripled \(up 191%\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
