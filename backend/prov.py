"""Provkör koden i kontakt.yaml utan AWS: python3 backend/prov.py"""
import base64, io, json, os, pathlib, sys, textwrap, types
from email import policy
from email.parser import BytesParser
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode
sent, n = [], {}
class Ses:
    def send_email(self, **k):
        if Ses.fel: raise RuntimeError
        sent.append(k)
Ses.fel = False
class Db:
    def update_item(self, Key, **k):
        i = Key['id']['S']; n[i] = n.get(i, 0) + 1
        return {'Attributes': {'antal': {'N': str(n[i])}}}
b = types.ModuleType('boto3'); b.client = lambda x: Ses() if x == 'sesv2' else Db(); sys.modules['boto3'] = b
os.environ.update(ALIAS='info@vassaklor.se', TILL='mal@example.com', STUDSAR='s@example.com', AVSANDARE='formular@vassaklor.se', TABELL='t', URSPRUNG='https://vassaklor.se,http://localhost:4000')
y = (pathlib.Path(__file__).parent / 'kontakt.yaml').read_text()
kod = textwrap.dedent(y.split('ZipFile: |\n')[1].split('\n  Adress:\n')[0])
m = {}; exec(kod, m)
OK = dict(namn='Åsa Öberg', epost='asa@gmail.com', rubrik='Fråga om kattunge', meddelande='Hej! Har ni kattungar? åäö')
def go(f=OK, ip='1', metod='POST', accept='application/json', b64=False, **h):
    sent.clear(); d = urlencode(f)
    return m['lambda_handler']({'headers': {'accept': accept, **h}, 'requestContext': {'http': {'method': metod, 'sourceIp': ip}}, 'isBase64Encoded': b64, 'body': base64.b64encode(d.encode()).decode() if b64 else d}, None)
r = go(b64=True, origin='https://vassaklor.se'); assert r['statusCode'] == 200 and len(sent) == 1
p = BytesParser(policy=policy.default).parsebytes(sent[0]['Content']['Raw']['Data'])
assert p['From'].addresses[0].display_name == 'Åsa Öberg' and p['From'].addresses[0].addr_spec == 'formular@vassaklor.se'
assert p['Reply-To'].addresses[0].addr_spec == 'asa@gmail.com' and p['To'] == 'info@vassaklor.se' and p['Subject'] == 'Fråga om kattunge (Åsa Öberg)' and 'åäö' in p.get_content()
assert go(metod='GET')['statusCode'] == 405 and go(origin='https://ond.se')['statusCode'] == 403
for k, v in (('namn', ''), ('namn', 'x' * 101), ('epost', 'fel'), ('epost', 'a@b.se\nBcc: c@d.se'), ('epost', 'a@b.se, c@d.se'), ('rubrik', ''), ('rubrik', 'x' * 121), ('meddelande', 'x'), ('meddelande', 'x' * 5001)):
    assert go({**OK, k: v}, ip='2')['statusCode'] == 400 and not sent, (k, v)
assert go({**OK, 'webbplats': 'x'}, ip='3')['statusCode'] == 200 and not sent
r = go({**OK, 'namn': 'A\r\nBcc: x@y.se'}, ip='4'); p = BytesParser(policy=policy.default).parsebytes(sent[0]['Content']['Raw']['Data']); assert not p['Bcc']
r = go({**OK, 'rubrik': 'A\r\nBcc: x@y.se'}, ip='8'); p = BytesParser(policy=policy.default).parsebytes(sent[0]['Content']['Raw']['Data']); assert not p['Bcc']
assert [go(ip='5')['statusCode'] for _ in range(6)] == [200] * 5 + [429]
r = go(ip='6', accept='text/html'); assert r['statusCode'] == 303 and r['headers']['location'].endswith('/tack.html')
Ses.fel = True; assert go(ip='7')['statusCode'] == 500; Ses.fel = False
# Robotkontrollen
fragor = []
def svar(x):
    def urlopen(url, data, timeout):
        fragor.append(parse_qs(data.decode()))
        if isinstance(x, Exception): raise x
        return io.BytesIO(json.dumps(x).encode())
    m['urlopen'] = urlopen
os.environ['TURNSTILE'] = 'hemlig'
KOD = {**OK, 'cf-turnstile-response': 'kod'}
bra = {'success': True, 'hostname': 'vassaklor.se'}
fel = lambda k: HTTPError('u', k, '', {}, None)
svar(bra); assert go(ip='20')['statusCode'] == 400 and not sent and not fragor
assert go({**OK, 'cf-turnstile-response': 'x' * 2049}, ip='20')['statusCode'] == 400 and not fragor
assert go(KOD, ip='20')['statusCode'] == 200 and len(sent) == 1 and fragor == [{'secret': ['hemlig'], 'response': ['kod']}]
for x, kod_ in ((bra | {'success': False, 'error-codes': ['timeout-or-duplicate']}, 400), (bra | {'hostname': 'ond.se'}, 400), ({}, 400), (fel(400), 400), (fel(503), 200), (URLError('nere'), 200), (TimeoutError(), 200)):
    svar(x); assert go(KOD, ip=f'21{x}')['statusCode'] == kod_ and len(sent) == (kod_ == 200), x
print('alla prov ok, kod', len(kod), 'tecken')
