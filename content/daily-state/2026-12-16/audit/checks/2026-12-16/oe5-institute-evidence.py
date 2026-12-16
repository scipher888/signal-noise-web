import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-institute-evidence', 'artifact': 'episode', 'type': 'objection', 'story': 'Agent scaling', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported internal telemetry and controlled experiments from The Anthropic Institute')
    if not q:
        return ctx.need('framing', None, 'Missing evidence framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Anthropic Institute.{0,100}(?:reports|reporting|released|study)') and ctx.art_has(r'internal.{0,50}(?:telemetry|agent hours|metrics)') and ctx.art_has(r'controlled (?:experiments|tests|settings)') else ctx.fail('framing', q, 'Distinguish company-reported internal telemetry from controlled experiments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
