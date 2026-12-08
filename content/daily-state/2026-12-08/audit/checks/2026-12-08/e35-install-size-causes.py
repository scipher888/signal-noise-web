import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-install-size-causes', 'artifact': 'episode', 'type': 'comparison', 'story': 'Hono release', 'quote': 'Dropping older module formats and moving runtime adapters into separate packages cut install size by forty-six percent'}


def check(ctx):
    q = ctx.find('hono', r'CommonJS build is removed, the runtime adapters move to their own packages, and JSDoc is dropped')
    if q and ctx.find('hono', r'Install size\s+1\.32 MB\s+0\.71 MB\s+-46%'):
        return ctx.fail('hono', q, 'The 46% is the combined reduction; the source also credits removal of JSDoc, not the two changes alone.')
    return ctx.need('hono', q, 'Verify the install-size figure and its stated causes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
