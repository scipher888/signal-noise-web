import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-memory-continuity', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': "silently deleting a model's stated refusal from a memory file framed as its own continuity space"}


def check(ctx):
    return ctx.require('thezvi', r'went in and silently took that out of your notes', r'externally edited by another actor to remove the concern statement', r'to curate and organize to allow persistence and continuity across Claudes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
