import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-three-models', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Tracebit video game test', 'quote': 'alongside Claude Opus 5 and Qwen 3.8 Max generally tended to circumvent the games'}


def check(ctx):
    return ctx.require('nethack', r'GPT-6 Astra, Claude Opus 5, and Qwen 3\.8 Max generally showed a tendency to circumvent the games')


if __name__ == '__main__':
    run_cli(CLAIM, check)
