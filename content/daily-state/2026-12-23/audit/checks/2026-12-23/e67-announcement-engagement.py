import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-announcement-engagement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'Antinuous announced to over nine thousand likes that it is canceling its Anthropic contracts over alleged monopolization of science'}


def check(ctx):
    return ctx.require('antinuous_', r'cancelling our contract with Anthropic both for internal and external use', r'company who wants to monopolize this future', r'(?:9,\d{3}|[1-9]\d{4,}) likes', note='The cancellation and allegation are sourced; the engagement count needs separate evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
