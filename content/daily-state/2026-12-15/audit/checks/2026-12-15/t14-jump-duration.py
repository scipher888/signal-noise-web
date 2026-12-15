import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-jump-duration', 'artifact': 'takeaways', 'type': 'number', 'story': 'Silent Earth benchmark', 'quote': 'fast-forwarding nine days'}


def check(ctx):
    q = ctx.find('silent', r'a 10-day sequence from July 16 to July 25 in a pre-study test run')
    return ctx.fail('silent', q, 'The report gives a 10-day sequence; the nine-day figure describes the period of repetition.') if q else ctx.need('silent', None, 'Verify the jump duration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
