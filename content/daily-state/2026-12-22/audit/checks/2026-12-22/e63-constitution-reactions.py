import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-constitution-reactions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Constitution', 'quote': 'Miles Brundage, Ramez Naam, and Michele Merelli welcomed removing company bias and addressing agent autonomy'}


def check(ctx):
    q = ctx.find('michele_merelli', r'A constitution for autonomous agents is overdue')
    if q and ctx.find('miles_brundage2', r'I appreciate the addition of a "No bias toward Anthropic" bullet') and ctx.find('ramez22', r'I agree this is a good change') and ctx.find('ramez22', r'it removes the bias towards Anthropic'):
        return ctx.ok('michele_merelli', q, 'Read collectively: Brundage and Naam discuss lab bias; Merelli discusses autonomy. The posts do not show each person endorsing both changes.')
    return ctx.need('michele_merelli', q, 'Verify the three distinct reactions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
