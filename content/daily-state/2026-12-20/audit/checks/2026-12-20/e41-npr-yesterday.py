import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-npr-yesterday', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'sworn filings detailed by NPR yesterday'}


def check(ctx):
    return ctx.require('safety', r'December 19, 2026\s*5:00 AM ET', r'plaintiffs included sworn declarations', r'In lawsuit filings, former employees of OpenAI and Anthropic detailed', note='Yesterday relative to the briefing’s stated December 20 date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
