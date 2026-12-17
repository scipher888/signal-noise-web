import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-petition-advocacy', 'artifact': 'episode', 'type': 'objection', 'story': 'TRACE Act', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Advocacy open letter and public petition')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:open letter|petition)[^.!?]{0,120}(?:oppos|urg|argu|warn)|(?:oppos|urg)[^.!?]{0,100}(?:TRACE Act)') else ctx.fail('framing', q, 'Identify the petition as advocacy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
