import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-police-soldiers', 'artifact': 'episode', 'type': 'comparison', 'story': 'Graczyk oversight clash', 'quote': 'similar to police and soldiers carrying guns'}


def check(ctx):
    return ctx.require('anthropic', r'for the same reasons we allow the military and police to have guns')


if __name__ == '__main__':
    run_cli(CLAIM, check)
