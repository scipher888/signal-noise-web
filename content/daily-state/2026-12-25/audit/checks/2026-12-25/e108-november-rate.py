import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-november-rate', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'sixteen point four points of annual growth'}


def check(ctx):
    return ctx.require('openai2', r'November figure estimated frontier growth of 16\.4 OECI points a year since August 2025')


if __name__ == '__main__':
    run_cli(CLAIM, check)
