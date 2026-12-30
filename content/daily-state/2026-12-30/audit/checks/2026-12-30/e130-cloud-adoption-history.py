import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-cloud-adoption-history', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'early cloud adoption stalled until strict tenant isolation became non-negotiable'}


def check(ctx):
    return ctx.require('framing', r'early cloud adoption (?:stalled|slowed).*tenant isolation', note='Historical and causal claim needs a separate source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
