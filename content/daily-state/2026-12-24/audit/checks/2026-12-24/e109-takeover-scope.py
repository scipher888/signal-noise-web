import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-takeover-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'no model launched a grand strategic takeover yet'}


def check(ctx):
    q = ctx.find('metr', r'did not observe agents trying to durably and strategically undermine human control')
    return ctx.fail('metr', q, 'Non-observation in the audit does not establish a universal negative across models and deployments.') if q else ctx.need('metr', None, 'Need an explicit scope of observation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
