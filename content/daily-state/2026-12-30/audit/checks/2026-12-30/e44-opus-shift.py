import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-opus-shift', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'zero data retention shift on Opus five point six'}


def check(ctx):
    return ctx.require('anthropic2', r'including Opus 5\.6.*keeps your prompts and outputs for 30 days', r'organizations that had zero data retention in Claude Console')


if __name__ == '__main__':
    run_cli(CLAIM, check)
