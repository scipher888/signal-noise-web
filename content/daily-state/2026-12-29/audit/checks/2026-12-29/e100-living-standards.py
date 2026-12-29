import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-living-standards', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'hoped continued AI improvement lifts ordinary living standards'}


def check(ctx):
    return ctx.require('snowden2', r'I hope that the continued improvement of AI models will translate into real improvements in ordinary people.s quality of life')


if __name__ == '__main__':
    run_cli(CLAIM, check)
