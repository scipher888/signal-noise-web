import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-extension-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'Researchers noted the VS Code extension shared the code path while the standalone Codex command line tool did not'}


def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'the VS Code extension has the same codex_turn_diff_event code'), 'This is a GitHub commenter’s observation; the snapshots do not establish the claimed researcher attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
