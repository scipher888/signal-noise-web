import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-diversity-credit', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math manuscripts', 'quote': "David Bryant and Paul Tupper's 2012 work on diversity theory"}


def check(ctx):
    return ctx.require('hn', r'David Bryant and Paul Tupper work on .Diversity Theory.', r'an idea in diversity theory, something that Bryant and Tupper had already studied by 2012')


if __name__ == '__main__':
    run_cli(CLAIM, check)
