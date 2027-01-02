import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-license-attributes', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'irrevocable, perpetual, transferable, sublicensable, royalty-free, worldwide license'}


def check(ctx):
    return ctx.require('grok5', r'you grant an irrevocable, perpetual, transferable, sublicensable, royalty-free, and worldwide right to SpaceXSI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
