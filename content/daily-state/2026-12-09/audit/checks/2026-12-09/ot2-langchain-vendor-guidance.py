import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-langchain-vendor-guidance', 'artifact': 'takeaways', 'type': 'objection', 'story': 'LangSmith white paper', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Vendor-published architectural white paper and LangSmith product guidance')
    if not q: return ctx.need('framing', None, 'Missing LangChain vendor framing.')
    if not ctx.art_has(r'vendor(?:-published)? (?:architectural )?white paper.{0,100}(?:LangSmith|product guidance)'): return ctx.fail('framing', q, 'Identify the white paper as LangSmith vendor guidance.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
