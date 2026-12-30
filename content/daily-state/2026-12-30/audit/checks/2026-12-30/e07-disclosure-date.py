import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-disclosure-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind intrusion', 'quote': 'Google disclosed on December twenty-ninth'}


def check(ctx):
    return ctx.require('deepmind', r'\bDec 29, 2026\b', r'Security teams recently identified unauthorized external access')


if __name__ == '__main__':
    run_cli(CLAIM, check)
