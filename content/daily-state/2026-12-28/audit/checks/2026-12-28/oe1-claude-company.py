import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-claude-company', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Desktop device check', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Addy Osmani.s company confirmation on X')
    if not ctx.art_has(r'company.reported|Anthropic (?:said|confirmed|reported)|Osmani (?:said|confirmed|wrote)'):
        return ctx.fail('framing', q, 'Attribute the shutdown and test explanation to the company or its representative.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
