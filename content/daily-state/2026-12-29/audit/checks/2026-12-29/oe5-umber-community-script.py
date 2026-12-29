import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-umber-community-script', 'artifact': 'episode', 'type': 'objection', 'story': 'Umber Finch', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Open-source community inspection script')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Rokas|LayoutXML|community|third.party|independent)[^.!?]{0,110}(?:script|checker)') and ctx.art_has(r'\b(?:offline|local logs|local files|local records|on your computer)\b') else ctx.fail('framing', q, 'Distinguish the community’s local inspection tool from Anthropic’s disclosure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
