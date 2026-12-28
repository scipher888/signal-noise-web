import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-anti-cheat', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude Desktop device check', 'quote': 'some Hacker News engineers compared it to anti-cheat against credential brokers'}


def check(ctx):
    return ctx.require('claude2', r'Hacker News.*as engineers debated', r'Other commenters.*game anti-cheat systems aimed at stopping credential brokers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
