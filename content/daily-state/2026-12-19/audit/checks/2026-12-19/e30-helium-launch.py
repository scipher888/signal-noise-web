import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-helium-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': 'Google DeepMind launched Gemini Helium'}


def check(ctx):
    return ctx.require('googledeepmind', r'@GoogleDeepMind: We.re dropping Gemini Helium')


if __name__ == '__main__':
    run_cli(CLAIM, check)
