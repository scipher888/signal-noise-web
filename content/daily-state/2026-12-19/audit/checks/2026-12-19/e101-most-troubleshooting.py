import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-most-troubleshooting', 'artifact': 'episode', 'type': 'opinion', 'story': 'GPT-Live-1.2', 'quote': 'Most real-world troubleshooting stalls because describing a screen or hardware problem in text is painfully slow compared to simply pointing a camera'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'Show it what you see, and it can walk you through what to do step-by-step'), 'An example does not establish the cause of most troubleshooting delays.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
