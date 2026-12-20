import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-before-hack', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Court filings', 'quote': "before July's Hugging Face hack"}


def check(ctx):
    q = ctx.find('safety', r'Following that discovery, the company tried to stop its staff from running the same evaluations, but failed to notify every employee')
    return ctx.need('safety', q, 'NPR places the notification failure before the hack, but does not date Korbak’s positive-framing allegations relative to the hack.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
