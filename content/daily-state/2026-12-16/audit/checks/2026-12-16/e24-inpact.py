import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-inpact', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'shared details with investigative group INPACT'}


def check(ctx):
    return ctx.require('russia', r'We have shared details of the activity with the investigative organization INPACT')


if __name__ == '__main__':
    run_cli(CLAIM, check)
