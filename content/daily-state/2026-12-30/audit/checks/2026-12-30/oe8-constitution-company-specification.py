import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-constitution-company-specification', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude constitution', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-published December 2026 specification')
    p = r'Anthropic.s (?:December )?constitution|Anthropic[^.!?\n]{0,50}(?:published|released)[^.!?\n]{0,55}constitution|published (?:constitution|text)[^.!?\n]{0,75}(?:constraints|bans)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the limits as part of the published specification, not verified model behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
