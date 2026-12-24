import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-subversion-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'METR observed no strategic human subversion'}


def check(ctx):
    q = ctx.find('metr', r'did not observe agents trying to durably and strategically undermine human control')
    return ctx.fail('metr', q, 'The claim drops durability and the specific object of the observed behavior: human control.') if q else ctx.need('metr', None, 'Need the observation and its scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
