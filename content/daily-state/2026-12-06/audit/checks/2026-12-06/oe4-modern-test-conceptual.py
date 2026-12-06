import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-modern-test-conceptual', 'artifact': 'episode', 'type': 'objection', 'story': 'Self-sustaining agents', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-proposed conceptual evaluation \(2023\); not an empirical benchmark or independent study')
    if not ctx.art_has(r'(?is)(?:Modern Turing Test|2023).{0,160}(?:conceptual (?:proposal|evaluation|test)|proposed test.{0,80}not (?:an empirical benchmark|an independent study)|not (?:an empirical benchmark|an independent study))'):
        return ctx.fail('framing', q, 'Distinguish Suleyman’s conceptual 2023 proposal from empirical results or an independent study.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
