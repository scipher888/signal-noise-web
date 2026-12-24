import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-salio-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'On X, unverified commentator Salio called the 3D showcase terrifying and linked it to OpenAI killing Sora'}


def check(ctx):
    return ctx.require('mr_salio', r'@Mr_Salio: GPT-Ada Is actually terifying', r'This is a full 3D scene', r'I finally understand why OpenAI killed Sora', r'External X commentator; affiliation unverified beyond public handle')


if __name__ == '__main__':
    run_cli(CLAIM, check)
