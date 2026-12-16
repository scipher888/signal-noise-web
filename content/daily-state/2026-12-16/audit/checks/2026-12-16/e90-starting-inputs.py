import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-starting-inputs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Adaptive exploits', 'quote': 'GPT-6 Cyber still started with source code and an existing reader primitive'}


def check(ctx):
    return ctx.require('dynamic', r'Using the live memory reader primitive from the vulnerability and a local copy of the NGINX source code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
