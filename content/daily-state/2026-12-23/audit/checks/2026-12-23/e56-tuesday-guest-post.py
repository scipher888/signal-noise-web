import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-tuesday-guest-post', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'In a Tuesday guest post'}


def check(ctx):
    if ctx.find('anthropic', r'Published\s*Dec 22, 2026'):
        return ctx.require('anthropicai', r'In this guest post, Prof\. Ben Safdi', note='The publication date, December 22, 2026, was Tuesday.')
    return ctx.need('anthropic', None, 'Publication date not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
