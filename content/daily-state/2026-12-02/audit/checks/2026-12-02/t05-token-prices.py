import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-token-prices', 'artifact': 'takeaways', 'type': 'number', 'story': 'Amazon Ergo', 'quote': 'one dollar input and three dollars output per million tokens'}


def check(ctx):
    return ctx.require('amazon', r'Ergo is priced at \$1 per million input tokens, \$3 per million output tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
