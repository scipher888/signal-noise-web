import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-hono-maintainer-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Hono v5 release', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Agent DX run counts and token savings are maintainer-reported')
    if not ctx.art_has(r'(?i)Hono.s internal benchmarks|maintainer[- ]reported.{0,40}(?:benchmarks|Agent DX)|Hono.{0,30}reported.{0,30}its own benchmarks'):
        return ctx.fail('framing', q, 'Attribute the benchmark results to Hono maintainers.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
