import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-democratic-governance', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Constitution', 'quote': 'Anthropic replies that training only imperfectly reflects the constitution and democratic institutions should decide AI moral status'}


def check(ctx):
    q = ctx.find('anthropic2222', r'because our training processes are imperfect, Claude won.t always fit the constitution.s vision')
    return ctx.need('anthropic2222', q, 'The post supports imperfect training and democratic governance, but does not establish that it is a reply to Naam or that institutions should settle the philosophical question itself.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
