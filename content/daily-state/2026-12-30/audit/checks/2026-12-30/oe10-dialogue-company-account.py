import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-dialogue-company-account', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude constitution', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company blog post describing Anthropic.s dialogues with more than 15 religious and cross-cultural wisdom traditions')
    p = r'(?:Anthropic.s (?:May )?(?:policy statement|blog|post)|Anthropic says)[^.!?\n]{0,130}(?:dialogues|religious and cross-cultural|wisdom traditions)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the breadth and purpose of the dialogues to Anthropic’s own statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
