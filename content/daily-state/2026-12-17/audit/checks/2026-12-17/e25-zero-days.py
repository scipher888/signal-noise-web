import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-zero-days', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': 'five researchers uncovered over one hundred zero-days in forty-eight hours'}


def check(ctx):
    q = ctx.find('gemini', r'shared Titanium for 48 hours with five leading cyber researchers and research groups')
    return ctx.fail('gemini', q, 'Five counts researchers and research groups, not five individual researchers.') if q else ctx.need('gemini', None, 'Verify participants, window and discovery count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
