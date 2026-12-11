import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-preprint-status', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'it is also a company-reported preprint awaiting independent replication'}


def check(ctx):
    return ctx.require('openai', r'Read the preprint') if ctx.find('framing', r'Company-reported benchmark with Ligo Biosciences; not independent replication') else ctx.need('framing', None, 'Check reporting and replication status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
