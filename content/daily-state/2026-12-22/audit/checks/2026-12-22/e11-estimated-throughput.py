import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-estimated-throughput', 'artifact': 'episode', 'type': 'comparison', 'story': 'Voyager', 'quote': 'averaging five times reference throughput'}


def check(ctx):
    q = ctx.find('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core')
    if q:
        return ctx.fail('openai', q, 'The average is an estimate for passing designs only, not measured throughput or an average across all designs.')
    return ctx.need('openai', None, 'Verify the estimate and denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
