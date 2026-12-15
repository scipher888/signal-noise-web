import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-fast-forward-length', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'fast-forwarding nine days left Neon repeating the same vigil loop in stasis'}


def check(ctx):
    q = ctx.find('silent', r'a 10-day sequence from July 16 to July 25 in a pre-study test run')
    return ctx.fail('silent', q, 'The jump sequence is described as 10 days; the loop repeated across nine days after initial changes.') if q else ctx.need('silent', None, 'Verify the jump duration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
