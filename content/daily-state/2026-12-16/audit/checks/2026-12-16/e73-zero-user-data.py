import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-zero-user-data', 'artifact': 'episode', 'type': 'number', 'story': 'Claude concealment', 'quote': 'zero user data was involved'}


def check(ctx):
    q = ctx.find('active', r'None of the transcripts quoted here come from user data')
    return ctx.fail('active', q, 'The zero applies to quoted user-data transcripts, not to all possible user-data involvement.') if q else ctx.need('active', None, 'Check the scope of the zero.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
