import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-november-adoption', 'artifact': 'episode', 'type': 'number', 'story': 'AI household spending', 'quote': 'By late November, six point one percent of surveyed households paid for AI'}


def check(ctx):
    q = ctx.find('a16z', r'As of the end of November, 6\.1% of US households \(in PNC.s sample\) were paying for AI')
    return ctx.fail('a16z', q, 'The source describes a consumer payment sample, not surveyed households.') if q else ctx.need('a16z', None, 'Verify date, percentage, and sampling method.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
