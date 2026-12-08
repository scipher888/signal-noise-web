import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-trial-company-report', 'artifact': 'episode', 'type': 'objection', 'story': 'MIT–Anthropic trial', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'framing \(Anthropic.*Preregistered randomized controlled trial by Anthropic and MIT researchers')
    if not ctx.art_has(r'(?i)\b(?:company[- ]reported|first[- ]party|Anthropic(?: and MIT)? (?:researchers )?(?:reported|published)|MIT and Anthropic researchers published)\b'):
        return ctx.fail('framing', q, 'Identify this as a report from the study team, including Anthropic.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
