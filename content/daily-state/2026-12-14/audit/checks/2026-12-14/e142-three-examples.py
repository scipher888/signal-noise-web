import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e142-three-examples', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily briefing', 'quote': 'from playing endless NetHack to churning out proofs and C++ engines'}


def check(ctx):
    q = ctx.find('nethack', r'NetHack.s impossible third level.*exhausted their entire two-hour time allocation')
    return ctx.need('nethack', q, 'NetHack play was bounded; assess whether “endless” is figurative and verify the specific proof and engine examples.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
