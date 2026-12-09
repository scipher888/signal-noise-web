import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-usual-fallback', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'When an agent acts for an entire team, developers usually fall back on a shared service account or long-lived API key.'}


def check(ctx):
    l = ctx.find('langchain', r'Most teams start by giving several agents one shared, long-lived API key')
    a = ctx.find('anthropic', r'where they often rely on a shared API key or a service account')
    if l and a: return ctx.ok('langchain', l, 'The majority wording comes from LangChain; Anthropic supplies the team context and service-account alternative but says often.')
    if a: return ctx.fail('anthropic', a, 'Often alone does not establish usually, nor does it establish key lifetime.')
    return ctx.need('anthropic', None, 'Need evidence for the stated team fallback.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
