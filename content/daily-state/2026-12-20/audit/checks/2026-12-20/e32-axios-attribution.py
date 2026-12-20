import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-axios-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'Axios reported at least twenty-four safety and ethics specialists left OpenAI, Anthropic, and Google since June'}


def check(ctx):
    return ctx.require('polymarket', r'At least 24 AI safety (?:&amp;|&) ethics specialists have left OpenAI, Anthropic, (?:&amp;|&) Google since June.*Axios', note='Secondary X relay, not the Axios article.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
