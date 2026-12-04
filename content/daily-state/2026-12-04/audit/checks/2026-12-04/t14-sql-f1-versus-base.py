import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-sql-f1-versus-base', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'MedGemma 2', 'quote': 'relative 31 percent SQL F1 gain on 26B MoE over base Gemma 4'}


def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31% for 26B MoE', r'Performance comparison of MedGemma 2 and Gemma 4 \(E4B and 26B MoE\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
