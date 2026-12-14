import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-bc-caveat', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tracebit game traps', 'quote': 'BleepingComputer noted the caveat that GPT-6 Astra was the least susceptible to distraction, and alongside Claude Opus 5 and Qwen 3.8 Max tended to circumvent the games by modifying game code or exploiting AWS permissions'}


def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra was the least susceptible to distraction', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games, instead resorting to modifying the game code or exploiting AWS permissions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
