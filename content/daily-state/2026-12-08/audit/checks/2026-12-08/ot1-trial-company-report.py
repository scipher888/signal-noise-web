import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-trial-company-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Claude Code trial', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'framing \(Anthropic.*Preregistered randomized controlled trial by Anthropic and MIT researchers')
    if not ctx.art_has(r'(?i)company[- ]reported|first[- ]party|MIT and Anthropic randomized trial|(?:MIT and Anthropic|Anthropic and MIT) (?:researchers )?(?:reported|published)'):
        return ctx.fail('framing', q, 'Identify the report as coming from the study team, including Anthropic.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
