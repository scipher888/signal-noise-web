import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-bottega-security', 'artifact': 'episode', 'type': 'objection', 'story': 'Bottega', 'quote': None}


def check(ctx):
    s = ctx.find('framing', r'Bottega.s app-window state architecture and security warning')
    p = r'(?is)(?:shell commands|edits files).{0,100}(?:without asking|as you|without confirmation)|(?:run|use) (?:it |Bottega )?in a (?:container|disposable checkout)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Carry the README warning about executing commands and editing files as the user.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
