import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-release-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'NemoChonks', 'quote': 'Viral X posts celebrated Mistral dropping raw BitTorrent magnet links right after quiet API listings'}


def check(ctx):
    q = ctx.find('sadalbert10', r'Exactly 16 minutes before those magnet links hit X.*quietly showed up in Mistral.s API')
    return ctx.need('sadalbert10', q, 'One informal post supplies this chronology; virality and multiple posts are not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
