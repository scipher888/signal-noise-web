import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-e4b-sql-f1', 'artifact': 'episode', 'type': 'comparison', 'story': 'MedGemma 2', 'quote': 'The compact E4B version more than doubles the base F1 score on SQL tasks'}


def check(ctx):
    return ctx.require('medgemma', r'On AgentEHR, an SQL-based EHR benchmark,.*F1 score over Gemma 4.*over 2\.5x the F1 score for E4B')


if __name__ == '__main__':
    run_cli(CLAIM, check)
