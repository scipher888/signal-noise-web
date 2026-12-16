import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-joint-disclosure', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'Anthropic, OpenAI, and Meta yesterday jointly disclosed separate disruptions of a deceptive military recruitment operation linked to Skala Technologies'}


def check(ctx):
    return ctx.require('russia', r'Published\s*Dec 15, 2026', r'Anthropic, OpenAI, and Meta each detected and disrupted activity on our respective services.*deceptively recruit foreign nationals', r'Together, we’re sharing details of this case', r'we assess with high confidence.*managed by Skala Technologies LLC', note='Yesterday is relative to the stated December 16 edition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
