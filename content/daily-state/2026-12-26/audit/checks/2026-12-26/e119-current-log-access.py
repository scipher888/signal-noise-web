import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-current-log-access', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR control report', 'quote': 'inference logs remain writable by running clusters'}


def check(ctx):
    q = ctx.find('metr2', r'From late October to late November, inference logs in the transcript store were permanently erasable or modifiable by some cluster jobs')
    return ctx.fail('metr2', q, 'The finding is historical and limited to some jobs, not proof of current access.') if q else ctx.need('metr2', None, 'Check current status and permission scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
