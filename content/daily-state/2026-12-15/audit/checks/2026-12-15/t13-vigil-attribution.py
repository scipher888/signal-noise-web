import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-vigil-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Silent Earth benchmark', 'quote': 'the report notes fast-forwarding nine days left Neon repeating a static daily vigil loop'}


def check(ctx):
    q = ctx.find('silent', r'a 10-day sequence from July 16 to July 25 in a pre-study test run')
    return ctx.fail('silent', q, 'Nine days describes the repeated loop, not the total duration of the fast-forward sequence.') if q else ctx.need('silent', None, 'Verify the fast-forward interval.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
