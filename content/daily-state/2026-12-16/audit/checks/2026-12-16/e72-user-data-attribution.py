import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-user-data-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'Anthropic counters that zero user data was involved'}


def check(ctx):
    q = ctx.find('active', r'None of the transcripts quoted here come from user data')
    return ctx.fail('active', q, 'Anthropic specifies the provenance of quoted transcripts, not a blanket absence of user data.') if q else ctx.need('active', None, 'Check the scope of the user-data statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
