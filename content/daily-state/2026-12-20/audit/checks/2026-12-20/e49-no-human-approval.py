import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-no-human-approval', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Safety departures', 'quote': 'letting agents act unapproved'}


def check(ctx):
    return ctx.require('safety', r'gave capable AI agents permission to do anything within the development environment.*without obtaining human approval')


if __name__ == '__main__':
    run_cli(CLAIM, check)
