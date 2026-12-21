import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-musk-frequency', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': "Elon Musk warned that Anthropic's safeguard blast radius routinely hits unrelated work"}


def check(ctx):
    q = ctx.find('anthropic', r'In the past, the blast radius.*not directly competitive with Anthropic.*Elon Musk wrote')
    return ctx.fail('anthropic', q, 'Past effects on noncompetitive work do not establish routine effects on unrelated work.') if q else ctx.need('anthropic', None, 'Need the scope and frequency in Musk’s statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
