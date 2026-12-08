import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-cli-server-stops', 'artifact': 'episode', 'type': 'number', 'story': 'Hono release', 'quote': 'zero of eighty-four killed neighboring processes'}


def check(ctx):
    return ctx.require('hono', r'Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine', r'With Hono CLI, it was 0 of 84 runs', note='Neighboring processes here means other projects’ dev servers, the measured outcome.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
