import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-text-versus-camera', 'artifact': 'episode', 'type': 'comparison', 'story': 'GPT-Live-1.2', 'quote': 'describing a screen or hardware problem in text is painfully slow compared to simply pointing a camera'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'Show it what you see, and it can walk you through what to do step-by-step'), 'No timed text-versus-camera comparison is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
