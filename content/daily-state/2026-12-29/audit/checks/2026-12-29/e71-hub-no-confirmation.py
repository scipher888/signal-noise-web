import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-hub-no-confirmation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia rumor', 'quote': "Nvidia's official Hugging Face hub offers zero confirmation of a February frontier release."}


def check(ctx):
    q = ctx.find('framing', r'does NOT verify the viral X rumor of an unreleased model beating GPT and Claude')
    if q and ctx.absent('nvidia', r'Feb(?:ruary)?\b.*(?:frontier|release|launch|debut)'):
        return ctx.ok('framing', q, 'Limited to the supplied hub snapshot; it does not disprove a release.')
    return ctx.need('framing', q, 'Review the snapshot for any explicit February announcement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
