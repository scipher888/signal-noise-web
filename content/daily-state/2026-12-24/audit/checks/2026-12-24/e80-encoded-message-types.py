import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-encoded-message-types', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'encoded love letters in delays, machine instructions, and outfit colors'}


def check(ctx):
    q = ctx.find('openai22', r'embedded love letters in machine instructions, used delays between programs to communicate musical notes and encoded poems in the colors of their wedding clothes')
    return ctx.fail('openai22', q, 'The report distinguishes love letters, musical notes, and poems; not all channels carried love letters.') if q else ctx.need('openai22', None, 'Need a source linking each channel to its message type.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
