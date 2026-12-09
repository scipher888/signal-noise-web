import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-langchain-vendor-guidance', 'artifact': 'episode', 'type': 'objection', 'story': 'LangChain Persistent Agents', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Vendor-published architectural white paper and LangSmith product guidance')
    if not q: return ctx.need('framing', None, 'Missing LangChain vendor framing.')
    if not ctx.art_has(r'vendor(?:-published)? (?:architectural )?(?:white paper|blueprint).{0,120}(?:LangSmith|product guidance)|LangChain.s.{0,60}white paper.{0,100}(?:pitches|promotes|product guidance)'): return ctx.fail('framing', q, 'Identify the paper as vendor guidance promoting LangSmith products.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
