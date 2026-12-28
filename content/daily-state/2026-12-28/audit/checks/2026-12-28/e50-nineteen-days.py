import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-nineteen-days', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini cryptanalysis safeguards', 'quote': 'within nineteen days'}


def check(ctx):
    q = ctx.find('gemini', r'December 27, 2026 Models')
    if q and ctx.find('superalesha2', r'Anthropic was first to ban this on December 8th'):
        return ctx.ok('gemini', q, 'December 8 to December 27 is 19 elapsed days; December 2 to December 27 is 25.')
    return ctx.need('gemini', q, 'Verify the start and end of the claimed interval.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
