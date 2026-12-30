import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-backlash-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic telemetry and retention', 'quote': "escalating backlash over Anthropic's telemetry and zero data retention changes"}


def check(ctx):
    return ctx.require('framing', r'(?:escalating|widening|growing) backlash over.*telemetry.*zero.data.retention', note='Coverage of both topics alone does not establish escalation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
