import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-naam-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI capability index', 'quote': 'On X, Ramez Naam praised recent transparency across OpenAI, Anthropic, and DeepMind'}


def check(ctx):
    q = ctx.find('ramez', r'incredible few months for increased transparency out of the leading AI companies')
    s = ctx.find('ramez22', r'new OpenAI data combined with last week.s Anthropic data and previous GDM data')
    return ctx.ok('ramez', q, s) if q and s else ctx.need('ramez', q, 'Need both praise and explicit lab references.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
