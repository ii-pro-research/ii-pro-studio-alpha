import csv
import io
import json
import re
from datetime import date
from urllib.parse import parse_qs

from courier_store import FIELDS, TOTALS, Store

LABELS = ('Заработок, коп.', 'Расходы, коп.', 'Пробег, м', 'Прибыль, коп.')


def field(params, key, default=None):
    values = params.get(key, [default])
    if len(values) != 1 or values[0] is None:
        raise ValueError('Missing or repeated field')
    return values[0]


def parse_date(text):
    day = date.fromisoformat(text)
    if day.isoformat() != text:
        raise ValueError('Expected YYYY-MM-DD')
    return day


def amount(text):
    if not re.fullmatch(r'[0-9]+', text):
        raise ValueError('Expected a nonnegative integer')
    number = int(text)
    if number >= 2**63:
        raise ValueError('Value too large')
    return number


def page(key, summary):
    inputs = ''.join(
        f'<p><label>{label} <input type="number" min="0" step="1" required '
        f'name="{name}" value="{summary["day"][name]}"></label></p>'
        for name, label in zip(FIELDS, LABELS)
    )
    sections = ''.join(
        f'<h2>{title}</h2><ul>' + ''.join(
            f'<li>{label}: {summary[period][name]}</li>'
            for name, label in zip(TOTALS, LABELS)
        ) + '</ul>'
        for period, title in [('day', 'День'), ('week', 'Неделя (пн–вс)'), ('month', 'Месяц')]
    )
    return (
        '<!doctype html><html lang="ru"><head><meta charset="utf-8">'
        '<title>Журнал курьера</title></head><body><h1>Журнал курьера</h1>'
        '<form action="/save" method="post">'
        f'<label>Дата <input type="date" name="date" value="{key}" required></label>'
        f'{inputs}<button>Сохранить</button></form>{sections}'
        '<a href="/export.csv">Скачать CSV</a></body></html>'
    )


def create_app(db_path):
    store = Store(db_path)

    def app(env, start_response):
        def send(status, body='', kind='text/plain', headers=()):
            data = body.encode('utf-8')
            start_response(status, [('Content-Type', kind + '; charset=utf-8'),
                                    ('Content-Length', str(len(data))), *headers])
            return [data]

        host = env.get('HTTP_HOST', '')
        match = re.fullmatch(r'127\.0\.0\.1(?::([0-9]{1,5}))?', host)
        if not match or int(match[1] or 0) > 65535:
            return send('400 Bad Request', 'Недопустимый Host')
        method, path = env['REQUEST_METHOD'], env.get('PATH_INFO', '/')
        if method == 'POST' and env.get('HTTP_ORIGIN') != 'http://' + host:
            return send('403 Forbidden', 'Недопустимый Origin')
        if (method, path) == ('POST', '/save'):
            try:
                size = int(env.get('CONTENT_LENGTH') or 0)
                if not 0 < size <= 8192:
                    raise ValueError('Invalid body length')
                body = env['wsgi.input'].read(size)
                if len(body) != size:
                    raise ValueError('Incomplete body')
                params = parse_qs(body.decode('utf-8'), keep_blank_values=True, errors='strict')
                key = parse_date(field(params, 'date')).isoformat()
                values = tuple(amount(field(params, name)) for name in FIELDS)
            except ValueError:
                return send('400 Bad Request', 'Проверьте дату и значения')
            store.save(key, values)
            return send('303 See Other', headers=[('Location', '/?date=' + key)])
        if (method, path) == ('GET', '/export.csv'):
            out = io.StringIO(newline='')
            writer = csv.writer(out)
            writer.writerow(('date', *TOTALS))
            writer.writerows(store.export())
            return send('200 OK', out.getvalue(), 'text/csv')
        if method != 'GET' or path not in ('/', '/summary'):
            return send('404 Not Found')
        try:
            params = parse_qs(env.get('QUERY_STRING', ''), keep_blank_values=True, errors='strict')
            default = date.today().isoformat() if path == '/' else None
            day = parse_date(field(params, 'date', default))
        except ValueError:
            return send('400 Bad Request', 'Неверная дата')
        summary = store.summary(day)
        if path == '/summary':
            return send('200 OK', json.dumps(summary), 'application/json')
        return send('200 OK', page(day.isoformat(), summary), 'text/html')

    return app
