import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-lawsuit-cache', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'a class action lawsuit and cache evidence over Claude Desktop telemetry'}


def check(ctx):
    return ctx.require('framing', r'Law firm docket page for a proposed class action', r'User-published GitHub repository of extracted macOS Chromium Simple Cache files', r'^STORY: Anthropic Faces Privacy Class Action and Sift Beacon Evidence Over Claude Desktop Telemetry')


if __name__ == '__main__':
    run_cli(CLAIM, check)
