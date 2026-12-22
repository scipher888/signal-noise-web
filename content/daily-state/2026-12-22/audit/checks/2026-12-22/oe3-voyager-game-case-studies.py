import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-voyager-game-case-studies', 'artifact': 'episode', 'type': 'objection', 'story': 'Voyager', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported game-development case studies built with GPT-Ada and Codex')
    p = r'(?:OpenAI (?:showcased|demonstrated|reported|says)|OpenAI.s (?:own )?(?:demo|case stud)).{0,160}(?:game development|games|CRITTERZ)|(?:game-development|CRITTERZ).{0,100}(?:OpenAI demo|OpenAI case study|company[- ]reported)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the game demonstrations to OpenAI’s case studies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
