import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-viral-manuscript-post', 'artifact': 'episode', 'type': 'attribution', 'story': 'BSD preprint', 'quote': 'a viral X post described an eight-hundred-ninety-six-page manuscript from an unreleased internal model'}


def check(ctx):
    q = ctx.find('haleeeemahh', r'OpenAI.s unreleased internal model just dropped an 896-PAGE PROOF')
    return ctx.need('haleeeemahh', q, 'The post makes the reported claim, but no reach metrics establish that it went viral.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
