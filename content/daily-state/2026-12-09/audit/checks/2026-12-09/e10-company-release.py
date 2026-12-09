import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-company-release', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': "Anthropic's announcement, which is a company release rather than an independent study"}


def check(ctx):
    return ctx.require('claudedevs', r'company announcement, not independent verification')


if __name__ == '__main__':
    run_cli(CLAIM, check)
