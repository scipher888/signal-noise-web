import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-monthly-judgments', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'asynchronous monitoring makes around eight billion judgments monthly'}


def check(ctx):
    return ctx.require('metr2', r'In early November 2026, the first stage LLM classifier made roughly eight billion judgments per month', note='Estimate for the assessment period, not a current measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
