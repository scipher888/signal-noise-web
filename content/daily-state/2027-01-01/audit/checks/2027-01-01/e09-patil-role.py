import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-patil-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'Anthropic engineering head Rahul Patil'}


def check(ctx):
    return ctx.require('anthropicai', r'I am Rahul Patil and I lead engineering here at Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
