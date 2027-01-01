import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-client-side-provenance', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Git diff uploads', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'isolated VM HTTPS capture; proves outbound upload')
    if not ctx.art_has(r'\b(?:Clark Holton|Mooth|GitHub reports)\b[^.!?]{0,120}\b(?:showed|reported|found|capture\w*)\b'):
        return ctx.fail('framing', q, 'Attribute the upload evidence to the external reports.')
    return ctx.ok('framing', q, 'External evidence is attributed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
