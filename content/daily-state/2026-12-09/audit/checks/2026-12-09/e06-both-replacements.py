import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-both-replacements', 'artifact': 'episode', 'type': 'number', 'story': 'Shared AI Agents', 'quote': 'two biggest releases both try to solve what replaces it'}


def check(ctx):
    a = ctx.find('anthropic', r'There are no shared keys, and access is scoped to the agent.s permissions')
    l = ctx.find('langchain', r'User-owned: automatically using the credentials of whoever triggered the run')
    if a and l: return ctx.need('langchain', l, 'Two sources describe alternatives to shared keys, but they do not establish the biggest ranking.')
    return ctx.need('anthropic' if not a else 'langchain', a or l, 'Need evidence from both releases about alternatives to the shared key.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
