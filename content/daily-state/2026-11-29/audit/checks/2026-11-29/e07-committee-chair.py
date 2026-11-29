import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-committee-chair', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee'}


def check(ctx):
    return ctx.require('uk', r'Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee')


if __name__ == '__main__':
    run_cli(CLAIM, check)
