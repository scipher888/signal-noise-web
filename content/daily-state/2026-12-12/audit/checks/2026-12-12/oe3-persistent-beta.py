import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-persistent-beta', 'artifact': 'episode', 'type': 'objection', 'story': 'Persistent mode', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Official vendor API documentation describing beta feature parameters')
    p = r'\bbeta\b[^.!?]{0,100}(?:persistent|Responses API)|(?:persistent|Responses API)[^.!?]{0,100}\bbeta\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State that persistent reasoning in the Responses API is beta.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
