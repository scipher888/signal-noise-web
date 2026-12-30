import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-muslim-participation-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude constitution', 'quote': "contrasting with Rashid's point that the Times named no Muslim scholar"}


def check(ctx):
    a = ctx.find('claude2', r'Navon described people associated with Christian, Jewish, Muslim, Sikh, Hindu')
    b = ctx.find('wallyrashid', r'The article does not mention any Muslim scholar')
    return ctx.ok('wallyrashid', b, a) if a and b else ctx.need('wallyrashid', b, 'Verify the distinction between participation and being named in coverage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
