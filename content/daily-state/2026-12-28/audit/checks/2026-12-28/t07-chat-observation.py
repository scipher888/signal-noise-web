import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-chat-observation', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'found no chat reading'}


def check(ctx):
    q = ctx.find('claude', r'They found no query for chat text, although they could not decode every command')
    if q and ctx.art_has(r'(?:every|all) command|no (?:observed|decoded) (?:chat|query)|did not (?:see|observe|find) (?:a |any )?chat(?:-text)? quer'):
        return ctx.ok('claude', q)
    if q:
        return ctx.fail('claude', q, 'No identified chat query in a partly decoded capture is narrower than an unqualified finding of no chat reading.')
    return ctx.need('claude', None, 'Verify the scope of the observation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
