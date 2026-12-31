import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-legal-technical-escalation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': "Anthropic's desktop telemetry backlash escalated legally and technically over the last twenty-four hours"}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Filed December 30, 2026'), 'Filing date is known; the publication time of the cache evidence and a common 24-hour window are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
