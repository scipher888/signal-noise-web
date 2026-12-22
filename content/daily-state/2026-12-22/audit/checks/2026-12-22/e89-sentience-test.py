import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-sentience-test', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Constitution', 'quote': 'before any credible test for sentience exists'}


def check(ctx):
    return ctx.need('anthropic22222', ctx.find('anthropic22222', r'Does Claude actually feel distress'), 'The study cannot answer that question; it does not establish that no credible test exists.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
