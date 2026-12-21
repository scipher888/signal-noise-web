import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-downgrade-confirmation', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': "Saturday's confirmation that the next Opus will auto-downgrade safeguarded sessions"}


def check(ctx):
    q = ctx.find('addysein2441', r'confirmed the next Opus will auto-downgrade sessions to older models whenever a safeguard trips')
    return ctx.need('addysein2441', q, 'The developer alleges confirmation on Dec 19; the supplied Anthropic reporting does not independently document it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
