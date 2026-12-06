import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-treaty-opinion', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'AI takeoff and treaties', 'quote': 'treating AI as a zero-sum weapon against China undermines future safety treaties'}


def check(ctx):
    return ctx.need(None, None, 'Strategic prediction; agreement is checked separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
