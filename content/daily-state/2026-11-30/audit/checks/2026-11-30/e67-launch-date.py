import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-launch-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Qwen Audio', 'quote': 'Qwen Audio 3.1 Live launched today as a managed QwenCloud service'}


def check(ctx):
    return ctx.require('alibaba_qwen', r'Meet Qwen-Audio-3\.1-Live', r'announcing its own managed service', r'Try it on QwenCloud', r'(?:launched|released|available) (?:today|(?:on )?30 Nov)', note='Announcement and hosting are documented; verify the calendar day separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
