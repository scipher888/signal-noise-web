import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-variance-timeouts', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Benchmark audit', 'quote': 'averages hiding timeouts and zero-or-one variance'}


def check(ctx):
    q = ctx.find('gpt63', r'ended with harness_exit, yet the published metadata records timedOut: false')
    v = ctx.find('gpt63', r'Reporting a single average of 0\.345 hides that one attempt earned full points while the other two earned almost nothing')
    return ctx.fail('gpt63', q, 'The audit ties hidden timeouts to metadata, and all-or-nothing variance to averaging; it does not tie both to averaging.') if q and v else ctx.need('gpt63', q, 'Need evidence of both reporting mechanisms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
