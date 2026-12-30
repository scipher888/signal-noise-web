import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-gilbert-title', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic retention terms', 'quote': 'Osano AI chief executive Arlo Gilbert'}


def check(ctx):
    return ctx.require('anthropic2', r'Arlo Gilbert.*(?:CEO|chief executive)', note='The byline and statement that he runs Osano are not an explicit CEO title.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
