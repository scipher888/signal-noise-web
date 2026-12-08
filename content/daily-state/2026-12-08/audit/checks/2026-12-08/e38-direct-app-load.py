import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-direct-app-load', 'artifact': 'episode', 'type': 'comparison', 'story': 'Hono release', 'quote': 'Instead of booting a background dev server on a network port, Hono CLI loads the app directly'}


def check(ctx):
    return ctx.require('honojs', r'It loads your app directly, so no dev server and no port')


if __name__ == '__main__':
    run_cli(CLAIM, check)
