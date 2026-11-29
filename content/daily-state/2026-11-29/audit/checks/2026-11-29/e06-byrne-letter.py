import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-byrne-letter', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'On November 27th, Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, wrote to Pip White'}


def check(ctx):
    return ctx.require('uk', r'Liam Byrne, who chairs the House of Commons Business, Innovation, Science and Trade Committee, made the request in a letter dated November 27\b', r'It went to Pip White')


if __name__ == '__main__':
    run_cli(CLAIM, check)
