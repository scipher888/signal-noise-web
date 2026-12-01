import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-mollick-author-synthesis', 'artifact': 'takeaways', 'type': 'objection', 'story': 'AI in multiplayer firms', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported executive observations and synthesis; cites Google and Stanford studies')
    if not ctx.art_has(r'\b(?:Mollick (?:argues|writes|says|summari[sz]es|synthesi[sz]es|cites)|Mollick.s (?:essay|synthesis|account)|author[ -]reported (?:observations|synthesis))\b'):
        return ctx.fail('framing', q, 'Present the organizational thesis and study summary as Mollick’s synthesis, not direct reporting of a new study.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
