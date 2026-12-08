import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-willison-workaround', 'artifact': 'episode', 'type': 'objection', 'story': 'Willison transcription app', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent developer hands-on report documenting local model sizes and a live-transcription workaround')
    if not ctx.art_has(r'(?is)Simon Willison.{0,240}(?:built|build).{0,240}(?:re-transcribes|re-processes|retranscribes|workaround)'):
        return ctx.fail('framing', q, 'Identify Willison’s hands-on app as a workaround, not native streaming or an independent benchmark audit.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
