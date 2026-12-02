import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-few-local-hosters', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'Few teams will host that locally'}


def check(ctx):
    q = ctx.find('amazon', r'run on Amazon Bedrock or deploy yourself')
    return ctx.need('amazon', q, 'The option to self-host does not quantify or forecast uptake.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
