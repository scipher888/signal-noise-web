import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-other-signatories', 'artifact': 'episode', 'type': 'attribution', 'story': 'Industry warning', 'quote': 'alongside Amazon, Apple, Cloudflare, Google, Microsoft, and Oracle'}


def check(ctx):
    return ctx.require('openai', r'Joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle')


if __name__ == '__main__':
    run_cli(CLAIM, check)
