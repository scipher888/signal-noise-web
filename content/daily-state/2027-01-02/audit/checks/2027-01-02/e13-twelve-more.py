import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-twelve-more', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'at least twelve more for alleged abusive behavior and recidivism'}


def check(ctx):
    q = ctx.find('blueemi99', r'at least a dozen more times.*mostly for.*abusive behavior.*recidivism')
    return ctx.fail('blueemi99', q, 'The count is for all additional bans; the stated reasons apply to most, not necessarily all.') if q else ctx.need('blueemi99', q, 'Find the count and scope of the reasons.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
