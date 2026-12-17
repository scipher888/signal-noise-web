import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-gated', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini Titanium', 'quote': "Google DeepMind's gated Gemini Titanium cybersecurity model"}


def check(ctx):
    q = ctx.find('googledeepmind', r'Gemini Titanium is our frontier cybersecurity model')
    g = ctx.find('gemini', r'Titanium is available to approved partners')
    return ctx.ok('googledeepmind', q, g) if q and g else ctx.need('googledeepmind', q, 'Check ownership and restricted access.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
