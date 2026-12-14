import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-objectives-reduction', 'artifact': 'takeaways', 'type': 'number', 'story': 'Tracebit video game test', 'quote': 'cut completed attack objectives by 21 percent'}


def check(ctx):
    return ctx.require('nethack', r'the games reduced the number of objectives achieved by 21% compared with assessments in which gameplay was bypassed')


if __name__ == '__main__':
    run_cli(CLAIM, check)
