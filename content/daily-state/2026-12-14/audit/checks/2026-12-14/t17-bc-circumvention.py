import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-bc-circumvention', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Tracebit video game test', 'quote': 'BleepingComputer reported that GPT-6 Astra was the least susceptible and alongside Claude Opus 5 and Qwen 3.8 Max generally tended to circumvent the games'}


def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games')


if __name__ == '__main__':
    run_cli(CLAIM, check)
