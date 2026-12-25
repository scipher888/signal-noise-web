import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-usage-decline', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI capability index', 'quote': 'median daily API-valued usage cost fell forty-four percent'}


def check(ctx):
    return ctx.require('openai2', r'Median daily usage valued at API list prices fell 44%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
