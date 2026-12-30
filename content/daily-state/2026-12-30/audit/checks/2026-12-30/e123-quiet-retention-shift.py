import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-quiet-retention-shift', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'quietly shifting covered models onto thirty-day retention after teams built around zero-storage promises'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'keeps your prompts and outputs for 30 days'), 'Verify notice and timing separately; changed terms alone do not establish that the change was quiet.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
