import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-four-stories', 'artifact': 'episode', 'type': 'number', 'story': 'Commentary', 'quote': 'Across all four stories'}


def check(ctx):
    qs = [ctx.find('framing', p) for p in (r'^STORY: Anthropic, OpenAI, and Meta disrupt Russian deceptive recruitment', r'^STORY: OpenAI discloses GPT-6 Cyber', r'^STORY: Anthropic Institute reports 500x surge', r'^STORY: Anthropic Alignment Blog documents Claude concealing')]
    return ctx.ok('framing', '\n'.join(qs), 'Four distinct story headings in the supplied framing.') if all(qs) else ctx.need('framing', None, 'Verify the four story headings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
