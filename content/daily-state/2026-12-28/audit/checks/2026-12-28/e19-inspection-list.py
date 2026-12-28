import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-inspection-list', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': 'checking hardware IDs, Trusted Platform Module and Secure Boot status, antivirus software, proxy ports, hosts files, loaded tools like Frida and Sandboxie, and five-second keyboard and mouse counts'}


def check(ctx):
    a = ctx.find('claude2', r'hardware identifiers.*Trusted Platform Module.*Secure Boot status.*proxy configurations.*hosts-file edits.*Frida.*Sandboxie')
    b = ctx.find('claude', r'They covered the Windows machine ID.*antivirus status')
    c = ctx.find('claude', r'counted key presses and mouse events for five seconds')
    d = ctx.find('superalesha', r'Listening TCP ports.*proxy like port 7890')
    if a and b and c and d:
        return ctx.ok('claude2', a, 'TNW: ' + b + ' ' + c + ' Fateev on proxy ports: ' + d)
    return ctx.need('claude2', a, 'Verify all items across the sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
