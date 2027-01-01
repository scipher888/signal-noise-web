import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-extension-versus-cli', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI telemetry', 'quote': 'the VS Code extension shared the code path while the standalone Codex command line tool did not'}


def check(ctx):
    return ctx.require('chatgpt2', r'the VS Code extension has the same codex_turn_diff_event code', r'The codex command line \(0\.180\.0\) sent no code', note='GitHub commenter evidence, limited to the examined versions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
