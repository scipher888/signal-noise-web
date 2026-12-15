import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-slow-apps-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'OpenAI and The Verge also note Skydive waits on slow apps and websites'}


def check(ctx):
    q = ctx.find('openai', r'Skydive still has to wait for apps and websites to respond just as you do')
    return ctx.need('openai', q, 'OpenAI supports the limitation; the supplied Verge framing does not verify that attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
