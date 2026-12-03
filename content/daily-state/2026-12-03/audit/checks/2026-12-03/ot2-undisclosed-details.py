import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-undisclosed-details', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Post-quantum migration', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'undisclosed company-reported discoveries')
    if not q:
        return ctx.need('framing', None, 'Nondisclosure caveat not found in framing.')
    p = r'undisclosed\s+(?:company[- ]reported\s+)?(?:findings|discoveries|details)|without releasing technical details publicly|(?:technical details|proofs)\s+(?:have not been (?:released|published)|remain undisclosed|are not public)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Company disclosure to government is not public disclosure of technical details.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
