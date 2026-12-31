import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-beta-exemption', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok distillation', 'quote': 'a two-hundred-dollar weekly cap exempting Grok'}


def check(ctx):
    q = ctx.find('spacex', r'but not to beta versions of Grok')
    return ctx.fail('spacex', q, 'The reported exemption is specifically for beta versions of Grok.') if q else ctx.need('spacex', None, 'Exemption wording not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
