import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-beta-availability', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Persistent mode', 'quote': 'a beta persistent mode in Codex and the Responses API'}


def check(ctx):
    q = ctx.find('openai2', r'Persistent reasoning is in beta in the Responses API')
    if q and ctx.find('gpt', r'introducing persistent mode in Codex and the Responses API'):
        return ctx.need('openai2', q, 'Both surfaces are documented, but the explicit beta designation is for the Responses API; verify whether beta is meant to cover Codex too.')
    return ctx.need('openai2', q, 'Verify beta status and availability separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
