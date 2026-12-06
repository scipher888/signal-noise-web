import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-opus-pass-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Agent security', 'quote': "Anthropic's Claude Opus 4.6 passed that lab test eighty-one percent of the time"}


def check(ctx):
    return ctx.require('framing', r'Anthropic.s Claude Opus 4\.6\b.*pass(?:ed| rate).*?(?<!\d)81\s*(?:%|percent)', note='The scan gives no model-specific pass rate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
