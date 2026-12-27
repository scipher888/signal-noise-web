import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-no-other-plan', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed AI', 'quote': 'without another plan'}


def check(ctx):
    return ctx.require('miles_brundage', r'companies boxed themselves into a corner by arguing that handover isn.t the plan while not having another plan')


if __name__ == '__main__':
    run_cli(CLAIM, check)
