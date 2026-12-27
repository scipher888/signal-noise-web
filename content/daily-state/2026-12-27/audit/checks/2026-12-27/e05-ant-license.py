import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-ant-license', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'Ant Group adopting a No Claude license'}


def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license', r'bar Anthropic and its linked firms')


if __name__ == '__main__':
    run_cli(CLAIM, check)
