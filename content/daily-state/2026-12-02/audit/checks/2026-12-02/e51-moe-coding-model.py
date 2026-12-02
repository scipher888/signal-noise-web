import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-moe-coding-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'mixture-of-experts coding model'}


def check(ctx):
    return ctx.require('amazon', r'Total parameters, mixture-of-experts transformer', r'Amazon Ergo is built for software engineering and agentic workflows')


if __name__ == '__main__':
    run_cli(CLAIM, check)
