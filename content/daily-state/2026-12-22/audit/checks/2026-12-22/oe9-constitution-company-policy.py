import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-constitution-company-policy', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Constitution', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-published policy and training design update under CC0 1\.0 license')
    p = r'Anthropic (?:released|published|updated).{0,95}Constitution|Anthropic.s.{0,35}Constitution'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the Constitution as Anthropic’s published policy and training guidance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
