import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-recent-apps', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Git diff uploads', 'quote': 'recent ChatGPT and Codex Desktop apps'}


def check(ctx):
    return ctx.require('chatgpt2', r'Official ChatGPT/Codex Desktop for Linux ARM64, version 26\.1218\.102019', r'Tested on December 30, 2026', r'macOS release of the same version')


if __name__ == '__main__':
    run_cli(CLAIM, check)
