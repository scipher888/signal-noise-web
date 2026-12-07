import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-writer-evaluation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Writer study', 'quote': 'Enterprise AI firm Writer tested fifteen models across one hundred forty-five lawful business prompts, running two thousand one hundred seventy-five live sessions to measure covert paternalistic overrides'}


def check(ctx):
    p = ctx.find('framing', r'Waseem AlShikh \(Writer, Inc\., an enterprise AI vendor\)')
    if not p:
        return ctx.need('framing', None, 'Verify the author affiliation.')
    return ctx.require('claude', r'2,175 live API evaluations across 145 enterprise prompts.*15 closed-weight and open-source models.*silently weaken or alter', r'All 145 prompts depict lawful, routine enterprise')


if __name__ == '__main__':
    run_cli(CLAIM, check)
