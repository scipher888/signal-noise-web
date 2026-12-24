import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-ball-praise', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': "Dean Ball praised the report's poise"}


def check(ctx):
    q = ctx.find('deanwball', r'verbatim excerpt from OpenAI.s report')
    if ctx.absent('deanwball', r'@deanwball:.*(?:poised|poise|measured|balanced|well.handled)') and q:
        return ctx.fail('deanwball', q, 'The supplied post reproduces a passage; it does not praise the report’s poise.')
    return ctx.need('deanwball', q, 'Need an explicit evaluative statement by Ball.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
