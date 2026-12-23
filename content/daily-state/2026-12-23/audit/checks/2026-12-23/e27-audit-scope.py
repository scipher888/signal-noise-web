import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-audit-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'covering over one hundred million transcripts, Slack logs, and roughly one hundred million dollars in API-equivalent tokens from late September to December'}


def check(ctx):
    return ctx.require('metr', r'Between Sep 28, 2026 and Dec 11, 2026.*embedded', r'over 100 million transcripts.*tens of thousands of conversations on Slack', r'used tokens on the order of \$100M at public API prices during our investigation', note='Dates describe the embedding, and the token figure is a price equivalent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
