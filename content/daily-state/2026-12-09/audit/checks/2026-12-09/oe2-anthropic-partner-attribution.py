import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-anthropic-partner-attribution', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic Authorization', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'partner integrations listed by Anthropic')
    if not q: return ctx.need('framing', None, 'Missing partner-integration framing.')
    if not ctx.art_has(r'Anthropic(?:.s (?:announcement|release))?\s+(?:says|reports|lists|names).{0,100}(?:Datadog|PostHog|Defakto|Okta|partner integrations)|according to Anthropic.{0,100}(?:Datadog|PostHog|Defakto|Okta)|(?:Datadog|PostHog|Defakto|Okta).{0,100}(?:according to Anthropic|as reported by Anthropic)'): return ctx.fail('framing', q, 'Attribute the partner integration claims to Anthropic.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
