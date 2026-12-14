import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-openai-release-framing', 'artifact': 'episode', 'type': 'objection', 'story': 'Astra usage limits', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported release announcement and internal benchmarks; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'OpenAI.{0,140}(?:company.reported|its own (?:release announcement|benchmarks)|internal benchmarks|announced).{0,180}(?:not independently replicated|not independent replication|no independent replication)') else ctx.fail('framing', q, 'Distinguish OpenAI’s company-reported release claims from independent replication of those claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
