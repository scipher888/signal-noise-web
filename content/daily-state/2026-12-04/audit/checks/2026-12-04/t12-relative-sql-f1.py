import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-relative-sql-f1', 'artifact': 'takeaways', 'type': 'number', 'story': 'MedGemma 2', 'quote': 'relative 31 percent SQL F1 gain'}


def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark, MedGemma 2 improves F1 score over Gemma 4 by a relative 31%')


if __name__ == '__main__':
    run_cli(CLAIM, check)
