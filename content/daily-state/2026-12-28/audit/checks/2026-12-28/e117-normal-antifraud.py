import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-normal-antifraud', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'Anti-fraud checks are normal in subsidized consumer software'}


def check(ctx):
    return ctx.need('claude2', ctx.find('claude2', r'likening the checks to commercial anti-fraud fingerprinting'), 'An analogy does not establish industry prevalence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
