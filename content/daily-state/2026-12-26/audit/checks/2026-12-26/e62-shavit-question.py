import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-shavit-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': "On X, OpenAI Foundation's Yo Shavit asked why inference logs were not read-only"}


def check(ctx):
    return ctx.require('metr', r'RID could erase key inference logs from the central transcript store', r'Yo Shavit \(OpenAI Foundation\):.*why are these not read-only')


if __name__ == '__main__':
    run_cli(CLAIM, check)
