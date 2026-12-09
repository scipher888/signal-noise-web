import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-december-eight', 'artifact': 'episode', 'type': 'comparison', 'story': 'Shared AI Agents', 'quote': 'On December 8th, Anthropic and LangChain came at the same shift from opposite sides of the stack.'}


def check(ctx):
    a = ctx.find('anthropic', r'Date December 8, 2026')
    l = ctx.find('langchain', r'December 8, 2026')
    if a and l: return ctx.need('anthropic', a, 'Dates match; the opposite-sides-of-the-stack characterization is an editorial comparison.')
    return ctx.need('anthropic' if not a else 'langchain', None, 'Check both publication dates and the architectural comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
