import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-unanswered-questions', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Court filings', 'quote': 'without answering questions about the former staff'}


def check(ctx):
    return ctx.require('safety', r'OpenAI did not respond to NPR.s questions about the former employees. statements')


if __name__ == '__main__':
    run_cli(CLAIM, check)
