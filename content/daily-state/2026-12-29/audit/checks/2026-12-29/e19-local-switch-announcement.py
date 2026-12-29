import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-local-switch-announcement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'Steinegger, who announced December twentieth his lab is moving to local open-weight models'}


def check(ctx):
    return ctx.require('steinegger', r'announced on December 20 that his lab was leaving Claude', r'December 20.*(?:open-weight models|its own servers)', note='The dated departure announcement and local open-weight plans are reported separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
