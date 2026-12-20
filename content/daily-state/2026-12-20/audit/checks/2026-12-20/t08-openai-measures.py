import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-openai-measures', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Court filings', 'quote': 'OpenAI affirmed its safety measures'}


def check(ctx):
    return ctx.require('safety', r'OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place')


if __name__ == '__main__':
    run_cli(CLAIM, check)
