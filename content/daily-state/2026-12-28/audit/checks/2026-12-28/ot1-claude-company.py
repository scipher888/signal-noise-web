import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-claude-company', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Claude Desktop device check', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Addy Osmani.s company confirmation on X')
    if not ctx.art_has(r'company.reported|Anthropic (?:said|confirmed|reported)|Osmani (?:said|confirmed|wrote)'):
        return ctx.fail('framing', q, 'Identify the shutdown as company-confirmed, not independently verified by the teardown.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
