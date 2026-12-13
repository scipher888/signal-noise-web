import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-definition-overlap', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': "key definitions overlapped with David Bryant and Paul Tupper's 2012 work on diversity theory"}


def check(ctx):
    return ctx.require('hn', r'an idea in diversity theory, something that Bryant and Tupper had already studied by 2012, called mean-width diversity', r'Its central definition is a very simple special case of the tensor geometry stuff', note='Unverified participant assessments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
