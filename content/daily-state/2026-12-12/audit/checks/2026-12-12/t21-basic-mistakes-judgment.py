import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't21-basic-mistakes-judgment', 'artifact': 'takeaways', 'type': 'opinion', 'story': 'METR case studies', 'quote': 'basic operational mistakes'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'in Blood on the Clocktower, they also made basic mistakes'), 'The authors describe basic mistakes; whether “operational” is the right characterization is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
