import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-exact-text', 'artifact': 'episode', 'type': 'comparison', 'story': 'Industry warning', 'quote': 'the exact same two sentences'}


def check(ctx):
    patterns = (r'We strongly support the guidance issued by the U\.S\. government', r'We are working to support organizations and governments')
    left = [ctx.find('anthropicai', p) for p in patterns]
    right = [ctx.find('openai', p) for p in patterns]
    if not all(left + right):
        return ctx.need('framing', ctx.find('framing', r'matching Anthropic.s publication'), 'Need the complete pair of sentences from both posts.')
    quote = '\n'.join(right)
    return ctx.ok('openai', quote, 'Both sentences agree verbatim.') if [s.strip() for s in left] == [s.strip() for s in right] else ctx.fail('openai', quote, 'At least one sentence differs from Anthropic’s.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
