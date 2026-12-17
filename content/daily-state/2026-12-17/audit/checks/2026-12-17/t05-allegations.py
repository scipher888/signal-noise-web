import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-allegations', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'AI safety lawsuit', 'quote': "the complaint's whistleblower allegations remain unproved in court"}


def check(ctx):
    return ctx.require('dummerspast39', r'complaint allegations remain unproved in court')


if __name__ == '__main__':
    run_cli(CLAIM, check)
