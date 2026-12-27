import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-viral-essay-causation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'a fierce clash over open versus closed AI erupted after Teortaxes published a viral essay criticizing Anthropic staffer Michael Graczyk'}


def check(ctx):
    return ctx.need('teortaxestex', ctx.find('teortaxestex', r'high-bookmark essay responding to Anthropic staffer @mgrczyk'), 'The note identifies a response essay, but does not establish virality or when the wider clash began.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
