import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-math-credit-allegation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Teknium and Da7em allege both labs locked math breakthroughs inside Claude Opus five point six and GPT-Ada without crediting collaborating mathematicians'}


def check(ctx):
    return ctx.require('da7_tech', r'The point Teknium raised is one of my biggest fears', r'OpenAI and Anthropic used data from mathematicians who worked with Claude and Codex to reach new discoveries in math', r'They never credited those mathematicians', r'locked math away.*Claude Opus 5\.6 and GPT-Ada', note='This is Da7em’s relay of the allegation, not independent corroboration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
