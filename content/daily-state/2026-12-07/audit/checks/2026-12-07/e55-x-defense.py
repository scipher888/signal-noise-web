import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-x-defense', 'artifact': 'episode', 'type': 'attribution', 'story': 'Frontier AI regulation', 'quote': 'On X, Anthropic CEO Dario Amodei defended his legislative record and pointed to his November essay proposing five rules for frontier AI'}


def check(ctx):
    q = ctx.find('darioamodei', r'we will support the five elements I outlined in my pacing essay last week')
    r = ctx.find('darioamodei', r'I disagree with your characterization of what Anthropic has done in the past')
    p = ctx.find('anthropic', r'November 2026')
    c = ctx.find('anthropic', r'As Anthropic’s CEO|as Anthropic’s CEO')
    if q and r and p and c:
        return ctx.ok('darioamodei', q, 'The X thread disputes the characterization of past work, and the essay identifies its date and the author’s role.')
    return ctx.need('darioamodei', q, 'Verify the defense, essay date, and author role.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
