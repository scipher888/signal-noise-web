import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-span-limit-history', 'artifact': 'episode', 'type': 'number', 'story': 'Organizational Agents', 'quote': 'span-of-control limits set around five or six reports in 1933'}


def check(ctx):
    q = ctx.find('mollick', r'In 1933, a management consultant named V\.A\. Graicunas pointed out that a manager with five subordinates has 100 possible relationships to keep track of, and that adding a sixth raises the number to 222')
    if q:
        return ctx.fail('mollick', q, '1933 dates the relationship calculation, not a precisely dated limit; the subsequent recommendation was for people whose work interlocks.')
    return ctx.need('mollick', None, 'Verify what happened in 1933 and the scope of the recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
