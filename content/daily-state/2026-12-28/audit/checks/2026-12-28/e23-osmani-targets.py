import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-osmani-targets', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'Osmani said the limited test targeted account farms and unauthorized resellers'}


def check(ctx):
    return ctx.require('claude2', r'Addy Osmani confirmed.*limited Claude Desktop device-check test to detect account farms and unauthorized resellers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
