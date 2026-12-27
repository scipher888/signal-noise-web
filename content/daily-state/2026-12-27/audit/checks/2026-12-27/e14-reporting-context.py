import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-reporting-context', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': "Primary reporting from MLQ and Flavio Copes's December twenty-sixth analysis temper that narrative"}


def check(ctx):
    q = ctx.find('nvidia', r'Newsroom uses AI tools.*produce its coverage')
    return ctx.fail('nvidia', q, 'MLQ summarizes the No Priors remarks rather than originating them; the scan calls it a newsroom summary.') if q and ctx.find('framing', r'Newsroom summary of CEO Jensen Huang') else ctx.need('nvidia', q, 'Verify the characterization of the reporting as primary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
