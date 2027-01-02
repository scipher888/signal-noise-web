import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-jimmykane-timeline', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': "On OpenAI's Codex Desktop GitHub issue, jimmykane traced raw diff uploads to June second builds after May line-fingerprint pull requests were removed"}


def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')


if __name__ == '__main__':
    run_cli(CLAIM, check)
