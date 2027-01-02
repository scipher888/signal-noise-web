import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-axios-tools', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'Axios also reported Anthropic removed a second device-tracking tool called Glistening Summit alongside Umber Finch'}


def check(ctx):
    q = ctx.find('closed', r'As reported by Axios, Anthropic recently removed a tool called .Glistening Summit,. which also appeared to collect device information')
    return ctx.fail('closed', q, 'The source says Glistening Summit appeared to collect device information, not that this was established.') if q else ctx.need('closed', q, 'Verify Axios attribution and the scope of its finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
