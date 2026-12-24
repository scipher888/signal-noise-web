import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-mccandlish-optimism', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': "Shlegeris noted Sam McCandlish's optimist argument that METR observed no strategic human subversion"}


def check(ctx):
    q = ctx.find('metr', r'did not observe agents trying to durably and strategically undermine human control')
    return ctx.fail('metr', q, 'The attributed finding is limited to durable and strategic efforts to undermine human control, not all strategic subversion.') if q else ctx.need('metr', None, 'Need McCandlish’s statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
