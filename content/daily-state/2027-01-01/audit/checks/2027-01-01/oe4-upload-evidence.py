import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-upload-evidence', 'artifact': 'episode', 'type': 'objection', 'story': 'OpenAI telemetry', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent static decompilation of macOS build.*isolated VM HTTPS capture')
    if not ctx.art_has(r'\b(?:Clark Holton|Mooth)\b[^.!?]{0,140}\b(?:intercepted traffic|network capture|HTTPS capture)\b'):
        return ctx.fail('framing', q, 'Identify the client-side capture as researcher-reported evidence.')
    return ctx.ok('framing', q, 'Capture provenance is present.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
