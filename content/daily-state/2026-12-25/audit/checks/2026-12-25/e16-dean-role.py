import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-dean-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'Google Chief Scientist Jeff Dean'}


def check(ctx):
    return ctx.require('jeffdean', r'Google Chief Scientist / former Gemini colleague')


if __name__ == '__main__':
    run_cli(CLAIM, check)
