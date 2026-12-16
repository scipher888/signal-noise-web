import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-live-adaptation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Adaptive exploits', 'quote': 'GPT-6 Cyber adapts an exploit in real time against a live server'}


def check(ctx):
    return ctx.require('openai', r'GPT-6 Cyber reliably achieved code execution on an NGINX test server under heavy load by adapting the exploit as it ran')


if __name__ == '__main__':
    run_cli(CLAIM, check)
