import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-notes-preliminary', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic notes', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'notes are presented as unpolished working ideas')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:rough|unpolished|preliminary) (?:working )?(?:notes|ideas)') else ctx.fail('framing', q, 'Describe the notes as preliminary working material.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
