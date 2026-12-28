import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-encrypted-file', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'According to MLQ and The Next Web, the Windows app carried an encrypted umber finch file'}


def check(ctx):
    a = ctx.find('claude2', r'unpacked an encrypted 255,597-byte file, resources/umber-finch\.bin, in Windows build')
    b = ctx.find('claude', r'It came as an encrypted file inside the app')
    c = ctx.find('claude', r'The check is called Umber Finch')
    if a and b and c:
        return ctx.ok('claude2', a, 'TNW also reports: ' + c + ' ' + b)
    return ctx.need('claude2', a, 'Verify both outlets independently.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
