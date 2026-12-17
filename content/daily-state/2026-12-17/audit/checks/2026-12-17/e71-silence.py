import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-silence', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'OpenAI and Anthropic stay silent'}


def check(ctx):
    return ctx.need('ns123abc', ctx.find('ns123abc', r'OpenAI & Anthropic are completely silent'), 'A commentator’s assertion cannot establish absence of public statements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
