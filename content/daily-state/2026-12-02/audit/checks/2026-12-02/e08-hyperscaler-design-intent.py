import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-hyperscaler-design-intent', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open-weight AI', 'quote': 'trillion-parameter open weights designed to pull agent workloads onto hyperscaler infrastructure'}


def check(ctx):
    q = ctx.find('amazon', r'built for software engineering and agentic workflows')
    return ctx.need('amazon', q, 'Agentic design and hosted availability do not establish an intent to draw workloads onto a hyperscaler.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
