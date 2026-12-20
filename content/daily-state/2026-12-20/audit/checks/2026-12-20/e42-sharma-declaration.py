import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-sharma-declaration', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'former Anthropic researcher Mrinank Sharma declared Anthropic eased security days before an early-2026 release to cover only basic insider theft'}


def check(ctx):
    return ctx.require('safety', r'About eight days before the release of a new AI model in early 2026, Anthropic relaxed at least one part', r'only focused on "basic" insider risks tied to theft', r'revealed in a declaration by Mrinank Sharma, a machine learning researcher who resigned from Anthropic', note='Only one part of the standards is described as narrowing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
