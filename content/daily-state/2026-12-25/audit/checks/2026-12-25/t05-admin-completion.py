import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-admin-completion', 'artifact': 'takeaways', 'type': 'number', 'story': 'Gemini medical benchmarks', 'quote': 'administrative task completion reached 23.3 percent'}


def check(ctx):
    q = ctx.find('gemini4', r'DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23\.3% on Neon')
    return ctx.fail('gemini4', q, '23.3% is Neon’s strict pass@1 on DAYJOB: Healthcare, not a general administrative completion rate.') if q else ctx.need('gemini4', None, 'Need benchmark and metric scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
