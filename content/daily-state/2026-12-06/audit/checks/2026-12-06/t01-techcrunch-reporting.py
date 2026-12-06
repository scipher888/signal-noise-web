import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-techcrunch-reporting', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI self-replication', 'quote': 'TechCrunch reports'}


def check(ctx):
    return ctx.require('framing', r'TechCrunch reporting citing Perplexity, Palisade Research, UK AISI RepliBench, and outside researchers', note='Supports the reporting attribution; exact benchmark results are checked separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
