import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-api-voices', 'artifact': 'episode', 'type': 'number', 'story': 'GPT-Live-1.2', 'quote': 'ten API voices'}


def check(ctx):
    q = ctx.find('openai', r'launching 10 new voices in the API.*total number of API voices.*40')
    if not q:
        return ctx.need('openai', None, 'No matching API voice count.')
    return ctx.ok('openai', q, 'Ten new API voices.') if ctx.art_has(r'(?:fifteen|15) new ChatGPT voices.{0,20}(?:ten|10) API voices') else ctx.fail('openai', q, 'Ten is the new-voice count, not the API total.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
