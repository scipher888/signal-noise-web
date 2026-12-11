import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-visible-reasoning', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Model Seven evaluation', 'quote': "In a sandbox escape test, an older monitor caught every escape when reading Model Seven's reasoning"}


def check(ctx):
    return ctx.require('asad0801', r'comes from a sandbox escape test', r'a monitor \(another AI, here Claude Opus 5\.5\)', r'When the monitor could see the model.s reasoning, its step-by-step thinking, no model tested got past it: 0%', r'A stronger monitor \(Anthropic.s internal Model 6\)', note='Specific to the zero-evasion test, not LinuxArena.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
