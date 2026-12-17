import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-joint-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Titanium', 'quote': 'Demis Hassabis and scientist Raluca Ada Popa say automated attacks require specialized defensive models across seven tasks'}


def check(ctx):
    q = ctx.find('demishassabis', r'Gemini Titanium brings frontier cyber defence to approved partners')
    return ctx.fail('demishassabis', q, 'The supplied Hassabis statement does not make the seven-task argument attributed to both speakers.') if q else ctx.need('demishassabis', None, 'Check the joint attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
