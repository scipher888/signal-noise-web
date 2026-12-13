import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-speed-privacy', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Offline Ergo demo', 'quote': 'trading speed for privacy'}


def check(ctx):
    return ctx.require('open', r'For the questions that matter most, a slow answer is acceptable', r'But an answer that leaks is not', r'On this laptop the question, the documents and the answer stay on the machine')


if __name__ == '__main__':
    run_cli(CLAIM, check)
