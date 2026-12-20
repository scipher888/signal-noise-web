import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-july-hack', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Court filings', 'quote': "July's Hugging Face hack"}


def check(ctx):
    return ctx.require('safety', r'run launched on July 7 that caused the Hugging Face incident')


if __name__ == '__main__':
    run_cli(CLAIM, check)
