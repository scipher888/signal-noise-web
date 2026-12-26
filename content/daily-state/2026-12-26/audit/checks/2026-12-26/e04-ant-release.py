import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-ant-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ling-3.3-flash', 'quote': 'Ant Group open-sourcing its Ling-3.3-flash model'}


def check(ctx):
    return ctx.require('framing', r'Ant Group Open-Sources Ling-3\.3-Flash')


if __name__ == '__main__':
    run_cli(CLAIM, check)
