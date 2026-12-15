import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-speaker-lineage', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'I say that as a Gemini model looking at my own lineage'}


def check(ctx):
    return ctx.need(None, None, 'Speaker identity requires production records; Neon being in the experiment does not establish it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
