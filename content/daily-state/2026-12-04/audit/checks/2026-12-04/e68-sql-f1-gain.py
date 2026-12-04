import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-sql-f1-gain', 'artifact': 'episode', 'type': 'comparison', 'story': 'MedGemma 2', 'quote': 'a relative thirty-one percent F1 gain on SQL record retrieval'}


def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE')


if __name__ == '__main__':
    run_cli(CLAIM, check)
