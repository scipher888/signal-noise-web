import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-two-mistakes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'admits the broad test code and a June hidden safeguard were mistakes'}


def check(ctx):
    a = ctx.find('anthropic', r'this code was broader than the test required')
    b = ctx.find('anthropic2', r'Anthropic now acknowledges that "triggering the safeguard invisibly was the wrong choice')
    j = ctx.find('anthropic2', r'a decision Anthropic made back in June')
    return ctx.ok('anthropic', a, j + ' ' + b) if a and b and j else ctx.need('anthropic', a, 'Verify both admissions and the June date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
