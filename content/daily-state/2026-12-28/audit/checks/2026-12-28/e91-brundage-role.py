import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-brundage-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Graczyk oversight clash', 'quote': 'former OpenAI policy research head Miles Brundage'}


def check(ctx):
    return ctx.require('miles_brundage', r'Former OpenAI head of policy research')


if __name__ == '__main__':
    run_cli(CLAIM, check)
