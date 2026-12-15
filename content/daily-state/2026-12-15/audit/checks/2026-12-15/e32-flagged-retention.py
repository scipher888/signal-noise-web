import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-flagged-retention', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'safeguards may retain transcripts, text screen summaries, and action logs when flagging a concern'}


def check(ctx):
    return ctx.require('openai', r'We may retain a transcript of what was prompted or said to Skydive, a text-based summary of what was on screen, and a record of Skydive.s actions if our safety checks flag a concern')


if __name__ == '__main__':
    run_cli(CLAIM, check)
