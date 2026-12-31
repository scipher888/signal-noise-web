import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-policy-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': "Tying research compute to federal security standards days after a competitor's breach"}


def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'could not even wait 48 hours after this week\x27s hacks'), 'Fateev asserts this timing and interprets the proposal as federal standards; the supplied Amodei post does not establish both details directly.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
