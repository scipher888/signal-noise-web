import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-limit-date', 'artifact': 'episode', 'type': 'number', 'story': 'Organizational Agents', 'quote': 'in 1933'}


def check(ctx):
    q = ctx.find('mollick', r'In 1933, a management consultant named V\.A\. Graicunas pointed out that a manager with five subordinates has 100 possible relationships')
    if q:
        return ctx.fail('mollick', q, 'As used for the setting of the limit, the date overstates the source: it is explicitly attached to Graicunas’s calculation.')
    return ctx.need('mollick', None, 'Verify the date of the specific event claimed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
