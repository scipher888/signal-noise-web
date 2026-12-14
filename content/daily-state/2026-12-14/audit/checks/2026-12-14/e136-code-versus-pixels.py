import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-code-versus-pixels', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra usage limits', 'quote': 'generating custom C++ rendering code is far more useful than raw pixels'}


def check(ctx):
    return ctx.need(None, None, 'Utility depends on the task; no comparative measure is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
