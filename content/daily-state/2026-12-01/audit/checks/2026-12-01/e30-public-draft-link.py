import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-public-draft-link', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': 'posted an unfinished draft link in public when casually asked'}


def check(ctx):
    q = ctx.find('mollick', r'when someone casually asked how a poster was coming along, it posted a link to the unfinished draft, which its owner had not wanted anyone to see yet')
    return ctx.need('mollick', q, 'The draft and casual request match; this incident’s sentence does not say who could see the link.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
