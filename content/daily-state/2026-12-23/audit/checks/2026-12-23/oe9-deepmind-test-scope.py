import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-deepmind-test-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind oversight agent', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Gray Swan AI testing on Gemini 3\.8 Flash and Google internal workflows')
    present = ctx.art_has(r'Gray Swan AI[^.!?]{0,90}Gemini (?:3\.8|three point eight) Flash') and ctx.art_has(r'(?:live )?internal Google workflows?|Google.s (?:live )?internal workflows?')
    return ctx.ok('framing', q) if present else ctx.fail('framing', q, 'Distinguish the named external test setup from the internal workflow sample.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
