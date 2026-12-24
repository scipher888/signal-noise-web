import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-nelson-interview', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': "Ars Technica interviewed former White House science official Alondra Nelson on states filling a regulatory gap as the Trump administration's anti-regulatory stance meets a new Congress demanding accountability"}


def check(ctx):
    return ctx.require('altman', r'Dr\. Alondra Nelson.*appear as a guest for a recent Ars Live discussion', r'Nelson served as acting director of the White House’s Office of Science and Technology Policy', r'what’s happening at the state level in the absence of federal regulations', r'Trump administration’s anti-regulatory approach is running headlong into a new Congress demanding accountability', r'states are trying to make up for the lack of federal action')


if __name__ == '__main__':
    run_cli(CLAIM, check)
