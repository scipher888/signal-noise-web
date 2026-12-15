import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-windows-europe', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'Windows and European Pro access planned soon'}


def check(ctx):
    return ctx.require('openai', r'Pro users outside of the European Economic Area, United Kingdom, and Switzerland', r'working to bring it to Pro users in these areas, and to Windows, soon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
