import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-osmani', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'Anthropic engineer Addy Osmani countered that humans decide what ships'}


def check(ctx):
    return ctx.require('simonw', r'Anthropic engineer Addy Osmani touched on that when he said:', r'Humans here decide what we ship')


if __name__ == '__main__':
    run_cli(CLAIM, check)
