import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-wiz', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': "Wiz's Red Agent bypassed cloud controls in fifteen minutes after three hundred seventy agent-hours failed"}


def check(ctx):
    q = ctx.find('wallstengine', r'approved security test in just 15 minutes, after other AI agents spent over 370 hours without finding a single critical flaw')
    return ctx.fail('wallstengine', q, 'The prior effort was over 370 hours and yielded no critical finding; the claim drops both qualifications.') if q else ctx.need('wallstengine', None, 'Verify timing and the prior-run outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
