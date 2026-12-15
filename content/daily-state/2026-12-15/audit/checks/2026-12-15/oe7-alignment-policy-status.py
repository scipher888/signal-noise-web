import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-alignment-policy-status', 'artifact': 'episode', 'type': 'objection', 'story': 'Human Understanding', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported alignment policy essay')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:OpenAI.s (?:alignment )?policy (?:essay|statement|post)|company-reported alignment policy|OpenAI.{0,45}published.{0,45}(?:policy essay|policy statement))') else ctx.fail('framing', q, 'Identify the publication as OpenAI’s policy essay or statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
