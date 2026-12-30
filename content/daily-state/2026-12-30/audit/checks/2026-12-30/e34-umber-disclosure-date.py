import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-umber-disclosure-date', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': "yesterday's Umber Finch disclosure"}


def check(ctx):
    q = ctx.find('anthropic2', r'On December 27th Addy Osmani at Anthropic responded')
    return ctx.need('anthropic2', q, 'Distinguish the Dec. 27 company response from the Dec. 29 Verge report and verify which disclosure the episode means.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
