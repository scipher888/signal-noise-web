import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-langchain-not-independent', 'artifact': 'episode', 'type': 'objection', 'story': 'LangChain Persistent Agents', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent empirical validation')
    if not q: return ctx.need('framing', None, 'Missing LangChain validation caveat.')
    if not ctx.art_has(r'(?:LangChain|LangSmith|vendor (?:white paper|blueprint)|the paper)[\s\S]{0,150}(?:not (?:an? )?independent (?:empirical )?(?:validation|study|evaluation)|not independently (?:validated|verified)|no independent (?:empirical )?validation)'): return ctx.fail('framing', q, 'Make clear that the LangChain paper is not independent empirical validation.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
