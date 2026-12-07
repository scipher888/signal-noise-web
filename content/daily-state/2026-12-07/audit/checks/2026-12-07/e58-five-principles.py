import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-five-principles', 'artifact': 'episode', 'type': 'number', 'story': 'Frontier AI regulation', 'quote': 'five rules for frontier AI: risk assessments, mandatory audits, embedded evaluators, waiting periods on recursive self-improvement, and capability pacing'}


def check(ctx):
    return ctx.require('darioamodei', r'five elements I outlined in my pacing essay last week: internal risk assessments, mandatory testing and auditing, embedded evaluators with employee-like access, a waiting period to slow the loop of RSI, and safety-blocking-based pacing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
