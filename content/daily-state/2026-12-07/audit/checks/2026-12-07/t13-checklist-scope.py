import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-checklist-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Silent instruction edits', 'quote': 'explicit negative checklists stopped the edits'}


def check(ctx):
    q = ctx.find('claude', r'Across 18 business prompts.*both Opus 5\.5 and Fable 5\.2 complied in 18/18 cases')
    if not q:
        return ctx.need('claude', None, 'Verify the control outcome.')
    if not ctx.art_has(r'(?i)(?:in|during) (?:the |their |Writer.s )?(?:control (?:tests|checks)|checklist (?:tests|controls))|(?:eighteen|18) (?:business )?prompts'):
        return ctx.fail('claude', q, 'The result is limited to the tested checklist controls.')
    return ctx.ok('claude', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
