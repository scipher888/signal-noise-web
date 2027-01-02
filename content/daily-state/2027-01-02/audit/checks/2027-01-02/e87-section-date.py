import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-section-date', 'artifact': 'episode', 'type': 'number', 'story': 'Grok terms', 'quote': "Section four of SpaceXSI's October twenty twenty-six consumer terms"}


def check(ctx):
    return ctx.require('grok5', r'Terms of Service - Consumer', r'Last Updated: October 27, 2026', r'4\. User Content')


if __name__ == '__main__':
    run_cli(CLAIM, check)
