import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-phrase-removal', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude constitution', 'quote': "that phrase disappeared from Anthropic's December twenty-first constitution update"}


def check(ctx):
    q = ctx.find('wallyrashid', r'on Dec\. 21, Anthropic released a new constitution with the line removed')
    if not ctx.absent('claude', r'severe or irreversible harm in the world'):
        return ctx.fail('claude', ctx.find('claude', r'severe or irreversible harm in the world'), 'Phrase appears in the December text.')
    return ctx.need('wallyrashid', q, 'December absence is checkable; verify January presence against the original version.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
