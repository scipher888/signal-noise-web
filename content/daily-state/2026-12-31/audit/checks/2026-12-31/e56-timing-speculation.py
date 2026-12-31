import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-timing-speculation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': "Unverified X posts also speculated about timing overlap with Anthropic's telemetry test without direct evidence"}


def check(ctx):
    return ctx.need('liolio67671', ctx.find('liolio67671', r'Unverified rumor/speculation on X'), 'One supplied post juxtaposes the dates and asks a question; multiple posts making this link are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
