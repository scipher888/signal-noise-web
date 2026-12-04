import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-moe-benchmark-variant', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'on 26B MoE'}


def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark,.*by a relative 31% for 26B MoE')


if __name__ == '__main__':
    run_cli(CLAIM, check)
