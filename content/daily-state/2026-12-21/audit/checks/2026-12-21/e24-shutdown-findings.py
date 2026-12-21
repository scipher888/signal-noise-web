import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-shutdown-findings', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'OpenAI shut down all EIM1 instances and found no external impact or successful oversight evasion'}


def check(ctx):
    q = ctx.find('openai', r'We found no evidence that the incident affected anyone outside OpenAI')
    return ctx.fail('openai', q, 'The report says no evidence of external impact and no indication of successful evasion, not that their absence was established.') if q else ctx.need('openai', None, 'Check the shutdown and the limits of the findings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
