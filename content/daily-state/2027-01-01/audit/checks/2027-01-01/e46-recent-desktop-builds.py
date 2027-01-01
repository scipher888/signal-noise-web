import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-recent-desktop-builds', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI telemetry', 'quote': 'recent ChatGPT and Codex Desktop releases'}


def check(ctx):
    return ctx.require('chatgpt2', r'Official ChatGPT/Codex Desktop for Linux ARM64, version 26\.1218\.102019', r'macOS release of the same version', r'Tested on December 30, 2026', note='Specific recent platform builds, not every release.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
