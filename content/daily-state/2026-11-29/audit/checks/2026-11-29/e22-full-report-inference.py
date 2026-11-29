import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-full-report-inference', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI safety oversight', 'quote': "simply seeing an evaluator's full report does not automatically tell you whether a safeguard works"}


def check(ctx):
    return ctx.need('uk2', ctx.find('uk2', r'cannot on their own provide assurance'), 'The source limits synthetic evaluations; applying this to full evaluator reports generally is an inference.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
