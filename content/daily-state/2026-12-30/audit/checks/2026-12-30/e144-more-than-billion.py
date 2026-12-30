import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e144-more-than-billion', 'artifact': 'episode', 'type': 'number', 'story': 'Discovery Loop', 'quote': 'over a billion dollars'}


def check(ctx):
    q = ctx.find('jeff', r'\$[\d.]+B seed round announced Dec 2026')
    m = re.search(r'\$(\d+(?:\.\d+)?)B\b', q or '', re.I)
    if not m:
        return ctx.need('jeff', q, 'No parseable December seed amount in billions.')
    return ctx.ok('jeff', q) if float(m[1]) > 1 else ctx.fail('jeff', q, 'The reported amount is not above $1 billion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
