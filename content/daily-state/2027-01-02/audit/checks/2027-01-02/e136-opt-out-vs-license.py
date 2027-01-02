import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-opt-out-vs-license', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms commentary', 'quote': 'A training opt-out toggle does not neutralize a sweeping perpetual content license'}


def check(ctx):
    return ctx.need('grok5', ctx.find('grok5', r'When logged into our Service, you can select whether or not you want us to use your User Content'), 'The text distinguishes the controls from the grant; the legal effect of opting out requires interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
