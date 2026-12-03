import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-matching-publishers', 'artifact': 'episode', 'type': 'attribution', 'story': 'Industry warning', 'quote': 'Anthropic and OpenAI published the exact same two sentences'}


def check(ctx):
    pairs = [(a, ctx.find(a, r'We strongly support the guidance issued by the U\.S\. government'), ctx.find(a, r'We are working to support organizations and governments')) for a in ('anthropicai', 'openai')]
    if any(not x or not y for a, x, y in pairs):
        return ctx.need('framing', ctx.find('framing', r'published identically by Anthropic and OpenAI'), 'Could not retrieve both sentences from each post.')
    if any(pairs[0][i].strip() != pairs[1][i].strip() for i in (1, 2)):
        return ctx.fail('openai', pairs[1][1] + '\n' + pairs[1][2], 'The two statement bodies differ.')
    return ctx.ok('openai', pairs[1][1] + '\n' + pairs[1][2], 'Both sentences match the Anthropic post verbatim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
